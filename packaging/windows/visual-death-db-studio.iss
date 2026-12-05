; Inno-Setup-Skript für Visual Death DB Studio (Windows). Erwartet dist\VisualDeathDBStudio aus PyInstaller.
; Aufruf: iscc /DVersion=0.5.1 packaging\windows\visual-death-db-studio.iss
#ifndef Version
  #define Version "0.0.0"
#endif

[Setup]
AppId={{6E2B4C7A-3F1D-4C55-9B7E-1D0A5C2F9E31}
AppName=Visual Death DB Studio
AppVersion={#Version}
AppPublisher=Päffgen IT
AppPublisherURL=https://github.com/peter1965p/visual-death-db-studio
DefaultDirName={autopf}\Visual Death DB Studio
DefaultGroupName=Visual Death DB Studio
DisableProgramGroupPage=yes
PrivilegesRequiredOverridesAllowed=dialog
OutputDir=..\..\dist
OutputBaseFilename=VisualDeathDBStudio-Windows-Setup
SetupIconFile=visual-death-db-studio.ico
UninstallDisplayIcon={app}\VisualDeathDBStudio.exe
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "de"; MessagesFile: "compiler:Languages\German.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktop"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "..\..\dist\VisualDeathDBStudio\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[InstallDelete]
; Umbenennung 0.6.0: Reste unter dem alten Namen „Pi DB Studio“ entfernen
Type: files; Name: "{app}\PiDBStudio.exe"
Type: files; Name: "{autodesktop}\Pi DB Studio.lnk"
Type: filesandordirs; Name: "{autoprograms}\Pi DB Studio"

[Icons]
Name: "{group}\Visual Death DB Studio"; Filename: "{app}\VisualDeathDBStudio.exe"
Name: "{autodesktop}\Visual Death DB Studio"; Filename: "{app}\VisualDeathDBStudio.exe"; Tasks: desktop

[Run]
Filename: "{app}\VisualDeathDBStudio.exe"; Description: "{cm:LaunchProgram,Visual Death DB Studio}"; Flags: nowait postinstall skipifsilent
