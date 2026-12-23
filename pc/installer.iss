[Setup]
AppName=Quan Ly Chat Luong Huan Luyen Chien Si Moi
AppVersion=2.0.0
AppPublisher=Tran Manh Cuong - Tieu doan 1 - Lu doan 96
DefaultDirName={autopf}\QLHL_CSM_Lu96
DefaultGroupName=Quan Ly Huan Luyen CSM
OutputDir=dist_installer
OutputBaseFilename=CaiDat_QLHL_CSM_PC_v2.0
SetupIconFile=app_icon.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "dist\QLHL_CSM\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Quan Ly Huan Luyen CSM"; Filename: "{app}\QLHL_CSM.exe"; IconFilename: "{app}\app_icon.ico"
Name: "{autodesktop}\Quan Ly Huan Luyen CSM"; Filename: "{app}\QLHL_CSM.exe"; IconFilename: "{app}\app_icon.ico"

[Run]
Filename: "{app}\QLHL_CSM.exe"; Description: "Mo phan mem ngay"; Flags: nowait postinstall skipifsilent
