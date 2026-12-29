; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{084A032C-D684-5605-9581-E2197AC20C60}
AppName=LED Bridge
AppVersion={#AppVersion}
AppVerName=LED Bridge {#AppVersion}
DefaultDirName={autopf}\LED Bridge
DefaultGroupName=LED Bridge
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBridgeSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBridge.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBridge\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Bridge"; Filename: "{app}\LEDBridge.exe"
Name: "{autodesktop}\LED Bridge"; Filename: "{app}\LEDBridge.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBridge.exe"; Description: "&Play LED Bridge now"; Flags: nowait postinstall skipifsilent
