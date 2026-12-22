using Roomy.Core;

namespace Roomy.Tests;

public sealed class DiskLabelTests
{
    static readonly (string, string)[] Wsl =
    [
        ("Ubuntu", @"C:\Users\you\AppData\Local\wsl\{1eb9286e-1}"),
        // Docker registers its own distros, with the UNC prefix Lxss sometimes stores.
        ("docker-desktop", @"\\?\C:\Users\you\AppData\Local\Docker\wsl\main"),
    ];

    [Fact]
    public void NamesDockerDisk() =>
        Assert.Equal("Docker 的磁盘。请在 Docker 中管理。",
            DiskLabel.Describe(@"C:\Users\you\AppData\Local\Docker\wsl\disk\docker_data.vhdx", Wsl));

    [Fact]
    public void DockerDistroDisksBelongToDocker()
    {
        // 否则发行版那一行会占上风，把 Docker 自己的磁盘说成 "docker-desktop (WSL) 磁盘"。
        Assert.Equal("Docker 的磁盘。请在 Docker 中管理。",
            DiskLabel.Describe(@"C:\Users\you\AppData\Local\Docker\wsl\main\ext4.vhdx", Wsl));
        Assert.Equal("Docker 的磁盘。请在 Docker 中管理。",
            DiskLabel.Describe(@"C:\Users\you\AppData\Local\Docker\wsl\disk\ext4.vhdx", Wsl));
    }

    [Fact]
    public void NamesWslDiskAfterItsDistro() =>
        Assert.Equal("Ubuntu（WSL）磁盘",
            DiskLabel.Describe(@"C:\Users\you\AppData\Local\wsl\{1eb9286e-1}\ext4.vhdx", Wsl));

    [Fact]
    public void NamesHyperVCheckpoint() =>
        Assert.Equal("Hyper-V 检查点。请在 Hyper-V 管理器中删除。",
            DiskLabel.Describe(@"C:\ProgramData\Microsoft\Windows\Hyper-V\Virtual Hard Disks\Win11_ABC.avhdx", Wsl));

    [Fact]
    public void LeavesOrdinaryFilesUnlabelled()
    {
        Assert.Null(DiskLabel.Describe(@"C:\pagefile.sys", Wsl));
        Assert.Null(DiskLabel.Describe(@"C:\Users\you\Downloads\image.iso", Wsl));
        // A .vhdx nobody claims is left alone rather than guessed at.
        Assert.Null(DiskLabel.Describe(@"D:\backups\old.vhdx", Wsl));
    }

    [Fact]
    public void NeedsTheDistroToClaimTheDisk() =>
        // Without a matching Lxss entry the path is left alone rather than guessed at.
        Assert.Null(DiskLabel.Describe(@"C:\Users\you\AppData\Local\wsl\{1eb9286e-1}\ext4.vhdx", []));

    [Fact]
    public void RegistryLookupCopesWithAnyMachine()
    {
        // No distro to assert against on CI, but the app's own path must not throw there.
        Assert.Null(DiskLabel.Describe(@"C:\nothing.vhdx"));
    }
}
