# Spectral

A modular social engineering toolkit with multiple lures for capturing camera, microphone, location, and file uploads. Built with Flask and vanilla JavaScript.

```bash    
                                          ░░              ░░░▒░                                     
                                         ░███▒         ░▒▓█████░                                    
                                       ░▓█▓▓▓▓███▒░▒████▓▓▓▓▓▓██░                                   
                                      ░▓█▓▓▓▓▓▓▓▓███▓▓▓▓▓▓▓▓▓▓▓▓█░                                  
                                      ▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█░                                 
                                     ▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██░                                
                                    ▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▒                                
                                   ▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█▒                               
                                 ░▓█▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█░                              
                                ░▒████████████████████████████████████░                             
                                ▒█████████████████████████████████████▓                             
                              ░▒███████████████████████████████████████░                            
                        ░  ░░░░███████████████████████▓▓▓▓▓▓▓███████████████▓▒░░░                   
                    ░░▓███▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓██▓░░               
                ░░██▓▓▓▓▓▓▓▓▓▓████████████████████████████████████████▓▒▓▓▓███████████▒░            
              ░▒█████▓▓▒▒░░░░░░▓███████████████████████████████████████░░           ░░░░            
                             ░░████████████████████████████████████████░░                           
                              ░▓███████████████████████████████████████░                            
                               ▓██████████████████████████████████████▓                             
                               ░██████████████████████████████████████░                             
                               ░▓████████████████████████████████████▓                              
                                ░███████████████████████████████████▓░                              
                                ░░██████████████████████████████████░                               
                                   ▓██████████████████████████████▒░                                
                                    ░████████████████████████████░                                  
                                      ░▓██████████████████████▓░                                    
                                         ░▓████████████████▓░                                       
                                            ░░░▒▓▓▓▓▓▓▒░░                                           
                                                                                                    
                                      ░░░▒▓██▓▓▓▓▒▓▓▓▓▓██▓▒░░                                       
                                     ▒▓█▓▓▓▒▒▒▒▓██▓▓▓▓▒▒▒▒▒▒▒▓▓░                                    
                                     ░▓ ░░░░░░████████████▒░░░░▒░                                   
                                   ░█▒▓░     ░███████████▓     ▓█▒░▓▒                               
                                ░░▓██▓▒▒     ▓███████████▓░    ▒░░░▓██▒                             
                                ░█████░▒▒   ░▓▒█████████▓▓    ▒▓░░░█████▒░                          
                             ░▒███████░░░▓▒░░█░▒███████▓░█░░▓▒░░░░████████▒░                        
                           ░▒█████████▒░░░░▓▒█░░▒██████░░█▓░░░░░░███████████▒░                      
                          ░███████████▓ ░░░░▒▓░░███████▒░░░░░░░░▒█████████████░░                    
                        ░▒█████████████░   ░░░░▓███████▒       ▒███████████████▓░                   
                       ░▓██████████████▓     ░░████████▓░     ░██████████████████░                  
                      ░█████████████████     ░██████████░    ░████████████████████░                 
                     ░██████████████████▒░   ░██████████░    ▓█████████████████████░                
                    ░▓███████████████████░  ░███████████▒   ▒███████████████████████░               
                   ░▒████████████████████░  ▒███████████▓░ ░████████████████████████▒░              
                   ░██████████████████████░ ▓████████████░░███████▒▓███▓░ ░██████████░              
                  ░▒██████████████████████▒▒█████████████░██████▒ ░░▓█░    ░█████████▓              
                  ░████████████████████████▓██████████████████▒░░▒▒░░▓░░░░░░▒█████████░             
                  ░███████████████████████████████████████████████████████████████████░             
                  ░███████████████████████████████████████████████████████████████████▒                       
```

---

## Features

- **4 Lure Templates**: PDF Converter, QR Scanner, Health Tracker, Music Recorder
- **Permission Mapping**: Each lure requests only the permissions it needs
- **Captcha Flow**: Google-style CAPTCHA overlay with blur effect
- **Data Capture**: Images (JPG), Audio (WebM), Location (GPS), Files (PDF)
- **Dashboard**: View all captured data with map markers and download links
- **No Database**: All data saved as files in `captures/` folder
- **Dark Theme**: Clean, modern UI with dark mode

---

## Structure

```text
Spectral/
├── server/
│   ├── app.py
│   ├── config.py
|   ├── requirements.txt
│   ├── routes/
│   │ ├── init.py
│   │ ├── upload.py
│   │ ├── dashboard.py
│   │ ├── download.py
│   │ └── lure.py
|   ├── utils/
│   │ ├── init.py
│   │ └── logger.py
|   ├── services/
│   │ ├── init.py
│   │ └── capture_service.py
|   ├── models/
│   │ ├── init.py
│   │ └── capture_model.py
│   ├── templates/
│   │ ├── index.html
│   │ ├── dashboard.html
│   │ ├── select_lure.html
│   │ └── lures/
│   │     ├── pdfconverter.html
│   │     ├── qr_scanner.html
│   │     ├── health.html
│   │     └── music.html
│   └── static/
|           ├── CSS/
|           |    └── style.css
│           ├── src/
│           │ ├── fakerecaptcha.css
│           │ └── fakerecaptcha.js
│           └── images/
│               ├── captcha_logo.svg
│               ├── captcha_spinner.gif
│               ├── captcha_arrow.svg
│               └── captcha-grid/
│                   ├── 1.jpg
│                   ├── 2.jpg
│                   ├── 3.jpg
│                   ├── 4.jpg
│                   ├── 5.jpg
│                   ├── 6.jpg
│                   ├── 7.jpg
│                   ├── 8.jpg
│                   └── 9.jpg
├── captures/
├── logs/
├── README.md
└── LICENSE
```

---

## Installation

### 1. Clone or download the project

```bash
git clone https://github.com/kaylbit/Spectral.git
cd Spectral

```

### 2. Install Python dependencies

```bash
cd server
chmod +x start.sh
./start.sh
```

### 3. Create the captures and logs folder

If the start script doesn't create it, you can manually create the captures and logs folder:

```bash
mkdir -p captures
mkdir -p logs
```

---

## Usage

### 1. Start the Flask server

```bash
cd server
python3 app.py
```

### 2. Expose via ngrok (required for camera and microphone)

```bash
ngrok http 5000
```

### 3. Select lure

| Lure              | Victim URL                             |
| ----------------- | -------------------------------------- |
| `PDF Converter`   | `https://abc123.ngrok.io/pdfconverter` |
| `QR Scanner`      | `https://abc123.ngrok.io/qr_scanner`   |
| `Health Tracker`  | `https://abc123.ngrok.io/health`       |
| `Music Recorder`  | `https://abc123.ngrok.io/music`        |

### 4. Send the URL to the victim

The victim opens the link and completes the CAPTCHA flow. Captured data is saved in the captures/ folder.

### 5. View captured data

Open https://127.0.0.1:5000/dashboard to see all captured data with map markers and download links.

---

## Lure Perminissions

Each lure is designed to request only the permissions that match its theme:

| Lure              | Camera         | Microphone     | Location       | File Upload    |
| ----------------- | ---------------|----------------|----------------|--------------- |
| `PDF Converter`   | `Not required` | `Not required` | `Not required` | `Required`     |
| `QR Scanner`      | `Required`     | `Not required` | `Not required` | `Not required` |
| `Health Tracker`  | `Not required` | `Not required` | `Required`     | `Not required` |
| `Music Recorder`  | `Not required` | `Required`     | `Not required` | `Not required` |

---

## Captured Files

All data is saved in the captures/ folder with the following structure:

| File Type              | Format         | Example Filename | 
| ------------- | -------|-----------------------------------|
| `Image`       | `JPG`  | `session123_1234567890_cam.jpg`   | 
| `Audio`       | `WebM` | `session123_1234567890_mic.webm`  | 
| `Metadata`    | `JSON` | `session123_1234567890_meta.json` |
| `Upload PDF`  | `PDF`  | `20260818_143022_document.pdf`    | 

```json
{
  "session_id": "abc-123-def",
  "lure_type": "health",
  "timestamp": "2026-08-18T14:30:22.123Z",
  "latitude": 37.7749,
  "longitude": -122.4194,
  "image_path": null,
  "audio_path": null
}
```

---

## Dashboard

The dashboard is available at /dashboard and displays:

* Stats: Total files, images, audio recordings, and PDFs
* Table: Session ID, lure type, timestamp, GPS coordinates
* Download Links: Images, audio files, and PDFs
* Map: GPS markers for captures with location data

---

## Requirements

* Python 3.6 or higher
* Flask 2.3.3+
* Flask-CORS 4.0.0+
* ngrok (for HTTPS exposure)
* Modern browser (Chrome, Firefox, Edge, Safari)

---

## Notes

* Camera, microphone, and GPS require HTTPS – use ngrok to expose the server
* GPS is only captured for the Health Tracker lure
* Audio is captured as WebM – can be played in modern browsers
* The selection page (/) and dashboard page (/dashboard) is only accessible from localhost (127.0.0.1)
* All data is saved locally in the captures/ folder – no external storage
* The captcha grid uses local images – place them in static/images/captcha-grid/

---

## Troubleshooting

### Permission errors

* Make sure you are using HTTPS (ngrok)
* Allow camera/microphone/location in browser settings
* Check browser console (F12) for errors

### Files not saving

* Ensure the captures/ folder exists and is writable
* Check the Flask terminal for error messages
* Verify that the /upload and /upload_file routes are registered

## Dashboard shows no data

* Wait for at least one capture to complete
* Check the captures/ folder for files
* Refresh the dashboard page

---

## License

MIT License – see LICENSE file for details.

---

## Disclaimer

This tool is for educational and authorized testing purposes only.

Use only on systems you own or have explicit permission to test. The author is not responsible for any misuse, damage, or legal consequences arising from the use of this software.

By using this software, you agree to comply with all applicable laws and regulations in your jurisdiction.

## Author

Spectral – built with ❤️ and a little bit of mischief.

---

## Contributing

Contributions are welcome. Please open an issue or submit a pull request.

## Acknowledgements

- [fake-captcha](https://github.com/75a/fake-captcha) – for the CAPTCHA widget
- [Flask](https://flask.palletsprojects.com/) – for the web framework
- [Leaflet](https://leafletjs.com/) – for the map on the dashboard
- [Font Awesome](https://fontawesome.com/) – for the icons