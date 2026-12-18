using System.IO;
using System.Text.Json;
using KeyPossum.Core;

namespace KeyPossum;

internal sealed class Settings
{
    public string? CustomCode {get;set;}
    public string? QualifiedFingerprint {get;set;}
    public bool SessionActive {get;set;}
    private static string FileName => Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"KeyPossum","settings.json");
    internal static Settings Load(string? path=null)
    {
        path ??= FileName;
        try {
            if(!File.Exists(path) || new FileInfo(path).Length>8192) return new();
            var value=JsonSerializer.Deserialize<Settings>(File.ReadAllText(path)) ?? new();
            if(!Combination.IsValid(value.CustomCode)) value.CustomCode=null;
            if(value.QualifiedFingerprint is not {Length:64} || !value.QualifiedFingerprint.All(Uri.IsHexDigit)) value.QualifiedFingerprint=null;
            if(value.SessionActive || File.Exists(path+".reset")){value.QualifiedFingerprint=null;value.SessionActive=false;}
            return value;
        } catch { return new(); }
    }
    internal bool RevokeQualification(string? path=null)
    {
        QualifiedFingerprint=null;
        path ??= FileName;
        try {
            Directory.CreateDirectory(Path.GetDirectoryName(path)!);
            // A failed replacement must not resurrect a previous confirmation on restart.
            File.WriteAllText(path+".reset", "");
            Save(path);
            return true;
        } catch { return false; }
    }
    internal void Save(string? path=null)
    {
        path ??= FileName;
        Directory.CreateDirectory(Path.GetDirectoryName(path)!);
        string temporary=path+".tmp";
        File.WriteAllText(temporary,JsonSerializer.Serialize(this));
        File.Move(temporary,path,true);
        File.Delete(path+".reset");
    }
}
