// The wire format is documented in Mozc's user_dictionary_storage.proto.
// Only the EigoKana dictionary is serialized here. Existing records are copied verbatim.
using System;
using System.Collections.Generic;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using System.Text.RegularExpressions;

namespace EigoKana
{
    public static class DictionaryStore
    {
        private const string Name = "EigoKana";
        private static readonly Encoding Utf8 = new UTF8Encoding(false, true);

        // Offsets include the field tag and length, so removing a dictionary doesn't
        // require decoding and re-encoding any neighbouring dictionary.
        private struct Field
        {
            public int Start, Data, End;
            public uint Tag;
            public ulong Value;
        }

        private static ulong ReadNumber(byte[] bytes, ref int pos, int end)
        {
            ulong number = 0;
            for (int shift = 0; shift <= 63; shift += 7)
            {
                if (pos == end || (shift == 63 && bytes[pos] > 1))
                    throw new InvalidDataException("Invalid integer in user_dictionary.db.");
                byte part = bytes[pos++];
                number |= ((ulong)part & 127) << shift;
                if (part < 128) return number;
            }
            throw new InvalidDataException("Invalid integer in user_dictionary.db.");
        }

        private static IEnumerable<Field> Fields(byte[] bytes, int start, int end)
        {
            int pos = start;
            while (pos < end)
            {
                Field field = new Field { Start = pos };
                ulong tag = ReadNumber(bytes, ref pos, end);
                if (tag < 8 || tag > UInt32.MaxValue)
                    throw new InvalidDataException("Invalid field in user_dictionary.db.");
                field.Tag = (uint)tag;
                ulong length = 0;
                switch (tag & 7)
                {
                    case 0: field.Value = ReadNumber(bytes, ref pos, end); break;
                    case 1: length = 8; break;
                    case 2: length = ReadNumber(bytes, ref pos, end); break;
                    case 5: length = 4; break;
                    default: throw new InvalidDataException("Unsupported dictionary format.");
                }
                if (length > (ulong)(end - pos))
                    throw new InvalidDataException("Truncated user_dictionary.db.");
                field.Data = pos;
                pos += (int)length;
                field.End = pos;
                yield return field;
            }
        }

        private static void PutNumber(Stream output, ulong value)
        {
            while (value >= 128)
            {
                output.WriteByte((byte)((value & 127) | 128));
                value >>= 7;
            }
            output.WriteByte((byte)value);
        }

        private static void PutBytes(Stream output, byte tag, byte[] value)
        {
            output.WriteByte(tag);
            PutNumber(output, (ulong)value.Length);
            output.Write(value, 0, value.Length);
        }

        // A stable nonzero ID also serves as a checksum. An edited or manually
        // imported dictionary must never be replaced on the strength of its name.
        private static ulong ContentId(byte[] bytes, int start, int length)
        {
            using (SHA256 sha = SHA256.Create())
            {
                byte[] digest = sha.ComputeHash(bytes, start, length);
                return BitConverter.ToUInt64(digest, 0) | 1UL;
            }
        }

        private static byte[] DictionaryRecord(ulong id, byte[] body)
        {
            using (var inner = new MemoryStream())
            using (var outer = new MemoryStream())
            {
                inner.WriteByte(8); // UserDictionary.id
                PutNumber(inner, id);
                inner.Write(body, 0, body.Length);
                PutBytes(outer, 18, inner.ToArray()); // UserDictionaryStorage.dictionaries
                return outer.ToArray();
            }
        }

        private static byte[] PersonalDictionary()
        {
            // Mirror the editor's default for a new profile. Keep the user's own
            // dictionary first in the "register a word" dialog.
            using (var body = new MemoryStream())
            {
                PutBytes(body, 26, Utf8.GetBytes("ユーザー辞書 1"));
                return DictionaryRecord(BitConverter.ToUInt64(Guid.NewGuid().ToByteArray(), 0) | 1UL,
                                        body.ToArray());
            }
        }

        private static byte[] BuildRecord(string file, out int count, out ulong id)
        {
            var conversions = new HashSet<string>(StringComparer.Ordinal);
            var readingPattern = new Regex(@"\A[a-zぁ-ゖー←↑→↓]{1,96}\z");
            var valuePattern = new Regex(@"\A[ァ-ヺ][ァ-ヺー・]{0,47}\z");
            var wordPattern = new Regex(@"\A[a-z]{2,48}(,[a-z]{2,48})*\z");
            var categories = new Dictionary<string, ulong>
            {
                { "品詞なし", 0 }, { "名詞", 1 }, { "短縮よみ", 2 }
            };
            count = 0;
            using (var body = new MemoryStream())
            {
                PutBytes(body, 26, Utf8.GetBytes(Name));
                foreach (string line in File.ReadLines(file, Utf8))
                {
                    count++;
                    string[] cols = line.Split('\t');
                    ulong pos;
                    if (cols.Length != 4 || !readingPattern.IsMatch(cols[0]) ||
                        !valuePattern.IsMatch(cols[1]) || !categories.TryGetValue(cols[2], out pos) ||
                        !wordPattern.IsMatch(cols[3]) || !conversions.Add(cols[0] + "\t" + cols[1]))
                        throw new InvalidDataException("Invalid or duplicate EigoKana.txt row " + count);
                    using (var entry = new MemoryStream())
                    {
                        PutBytes(entry, 10, Utf8.GetBytes(cols[0])); // reading
                        PutBytes(entry, 18, Utf8.GetBytes(cols[1])); // candidate
                        PutBytes(entry, 34, Utf8.GetBytes(cols[3])); // English spelling
                        entry.WriteByte(40);
                        PutNumber(entry, pos);
                        PutBytes(body, 34, entry.ToArray());
                    }
                }
                if (count < 1 || count > 1000000)
                    throw new InvalidDataException("Invalid dictionary size.");
                byte[] content = body.ToArray();
                id = ContentId(content, 0, content.Length);
                return DictionaryRecord(id, content);
            }
        }

        private static void InspectDictionary(byte[] bytes, Field dict,
                                              out string name, out ulong id, out int body)
        {
            name = null;
            id = 0;
            body = dict.Data;
            bool hasId = false;
            foreach (Field field in Fields(bytes, dict.Data, dict.End))
            {
                switch (field.Tag >> 3)
                {
                    case 1:
                        if (field.Tag != 8 || hasId)
                            throw new InvalidDataException("Invalid dictionary ID.");
                        hasId = true;
                        id = field.Value;
                        if (field.Start == dict.Data) body = field.End;
                        break;
                    case 3:
                        if (field.Tag != 26 || name != null)
                            throw new InvalidDataException("Invalid dictionary name.");
                        name = Utf8.GetString(bytes, field.Data, field.End - field.Data);
                        break;
                    case 4:
                        if (field.Tag != 34)
                            throw new InvalidDataException("Invalid dictionary entry.");
                        foreach (Field part in Fields(bytes, field.Data, field.End))
                        {
                            switch (part.Tag >> 3)
                            {
                                case 1: case 2: case 4: case 12:
                                    if ((part.Tag & 7) != 2)
                                        throw new InvalidDataException("Invalid entry string field.");
                                    Utf8.GetCharCount(bytes, part.Data, part.End - part.Data);
                                    break;
                                case 5:
                                    if (part.Tag != 40)
                                        throw new InvalidDataException("Invalid entry category.");
                                    break;
                            }
                        }
                        break;
                }
            }
            if (String.IsNullOrEmpty(name))
                throw new InvalidDataException("Unnamed dictionary. Check it in Google Dictionary Tool.");
        }

        // An empty dictionary path requests uninstallation. A null result is a no-op.
        public static byte[] Edit(byte[] source, string dictionary, out int count)
        {
            count = 0;
            ulong newId = 0;
            byte[] replacement = String.IsNullOrEmpty(dictionary) ? null :
                                 BuildRecord(dictionary, out count, out newId);
            int total = 0;
            bool knownFormat = source.Length == 0;
            var target = new Field { Start = source.Length, End = source.Length };
            foreach (Field field in Fields(source, 0, source.Length))
            {
                if (field.Tag == 8)
                {
                    knownFormat = true;
                    continue;
                }
                if (field.Tag != 18)
                {
                    if ((field.Tag >> 3) <= 2)
                        throw new InvalidDataException("Unsupported user_dictionary.db format.");
                    continue; // retain other top-level fields
                }

                knownFormat = true;
                total++;
                string name;
                ulong id;
                int body;
                InspectDictionary(source, field, out name, out id, out body);
                if (!String.Equals(name, Name, StringComparison.OrdinalIgnoreCase))
                {
                    if (newId != 0 && id == newId)
                        throw new InvalidDataException("This EigoKana release is present under another name.");
                    continue;
                }
                if (target.Start != source.Length || name != Name || body == field.Data ||
                    id != ContentId(source, body, field.End - body))
                    throw new InvalidDataException(
                        "EigoKana was edited or imported separately. Check it in Dictionary Tool. " +
                        "Save your edits in a separate dictionary before removing the old copy manually.");
                target = field;
            }

            if (!knownFormat)
                throw new InvalidDataException("Unrecognized dictionary database.");
            bool found = target.Start != source.Length;
            if (!found && replacement == null) return null;
            if (!found && total >= 100)
                throw new InvalidOperationException("Google Japanese Input already has 100 dictionaries.");
            if (found && replacement != null && SameRecord(source, target, replacement)) return null;

            using (var result = new MemoryStream())
            {
                result.Write(source, 0, target.Start);
                if (total == 0)
                {
                    byte[] personal = PersonalDictionary();
                    result.Write(personal, 0, personal.Length);
                }
                if (replacement != null)
                    result.Write(replacement, 0, replacement.Length);
                result.Write(source, target.End, source.Length - target.End);
                return result.ToArray();
            }
        }

        private static bool SameRecord(byte[] source, Field field, byte[] expected)
        {
            if (field.End - field.Start != expected.Length) return false;
            for (int i = 0; i < expected.Length; i++)
                if (source[field.Start + i] != expected[i]) return false;
            return true;
        }
    }
}
