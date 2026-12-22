; Roomy-CN installer (Inno Setup 6). Per-user install, no admin prompt.
#ifndef AppVersion
  #define AppVersion "0.1.9"
#endif

[Setup]
AppId={{A7C4E8D1-3B62-4F5A-9C0E-71D4B2F6A832}
AppName=Roomy-CN
AppVersion={#AppVersion}
AppPublisher=SumSafe
AppPublisherURL=https://github.com/SumSafe/Roomy-CN
AppSupportURL=https://github.com/SumSafe/Roomy-CN/issues
DefaultDirName={localappdata}\Programs\Roomy-CN
DefaultGroupName=Roomy-CN
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=Roomy-CN-Setup
SetupIconFile=..\src\Roomy\Assets\roomy.ico
UninstallDisplayIcon={app}\Roomy-CN.exe
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0.19041

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\dist\publish\Roomy-CN.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Roomy-CN"; Filename: "{app}\Roomy-CN.exe"
Name: "{autodesktop}\Roomy-CN"; Filename: "{app}\Roomy-CN.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Roomy-CN.exe"; Description: "启动 Roomy-CN"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{app}\Roomy-CN.exe"; Parameters: "--uninstall"; Flags: runhidden waituntilterminated; RunOnceId: "RoomyCNBackground"

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueName: "Roomy-CN"; Flags: dontcreatekey uninsdeletevalue
