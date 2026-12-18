using System.Security.Cryptography;
using System.Text;

namespace KeyPossum.Core;

public static class DeviceFingerprint
{
    public static string Create(string os, string version, int digitizer, IEnumerable<string> devices)
    {
        var names = string.Join("\n", devices.Order(StringComparer.Ordinal));
        string identity = $"{os}|{version}|{digitizer}|{names}";
        return Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(identity)));
    }
}
