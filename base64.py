import base64; from pathlib import Path; import mimetypes; 
files=['logos/prestec.png','logos/gazpromneft.png','logos/g-energy.png','logos/logo_sin_nombre.png']; 
for f in files:
 p=Path(f); 
 b=base64.b64encode(p.read_bytes()).decode('utf-8'); 
 print(p.name+' => data:image/png;base64,'+b+'\n')
