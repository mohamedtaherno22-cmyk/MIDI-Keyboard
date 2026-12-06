# MIDI Keypad

This is my attempt to design a MIDI keypad from scratch. I drew inspiration from devices like the AKAI MPK Mini MK3, KORG nanoKEY2, and the Hack Club team's keypad. I used KiCad for the schematic and PCB design, with an ESP32S as the MCU.

# Features
- **9 Capacitive Touch Keys.**
- **3 Rotary Encoders.**
- **4 Mechanical Keyboard Switches.** Additional tactile inputs.
- **2 Slide Potentiometers:** For controlling continuous values.
- **ESP32S (30-pin):** MCU responsible for handling the inputs and MIDI functionality.

# Hardware
- ESP32S (30-pin): MCU that processes the inputs and handles MIDI communication.
- 9 Capacitive Touch Keys: Detect touch inputs for triggering MIDI signals.
- 3 Rotary Encoders: Allow for adjusting parameters and values.
- 4 Mechanical Keyboard Switches: Provide additional tactile inputs.
- 2 Slide Potentiometers: Allow for continuous control over MIDI parameters.
- Custom PCB: A custom-designed PCB that houses all the components.

# BOM 
| **Item** | **Qty** | **Supplier** | **Cost/Item** | **Total Cost** | **Link** |
|----------|---------|--------------|---------------|----------------|----------|
| ESP-32S 30-pin Development Board | 1 | RAM Electronics | $5.08 | $5.08 | [Link](https://www.ram-e-shop.com/) |
| EC11 Rotary Encoder with Push Button | 3 | RAM Electronics | $0.45 | $1.35 | [Link](https://www.ram-e-shop.com/) |
| Linear Slide Potentiometer (20KΩ, 20mm) | 2 | Amazon | $1.45 | $2.90 | [Link](https://www.amazon.eg/) |
| 10KΩ Resistors (1/4W, 2pcs) | 2 | Amazon | $0.91 | $1.82 | [Link](https://www.amazon.eg/) |
| Mechanical Keyboard Switches (3pcs) | 1 | Amazon | $4.06 | $4.06 | [Link](https://www.amazon.eg/) |
| Mechanical Keyboard Switch (1pc) | 1 | Amazon | $1.92 | $1.92 | [Link](https://www.amazon.eg/) |
| PCB | 1 | metadonia | $8.10 | $8.10 | [Link](https://metanoia-eg.com/pcbfab/) |
| Estimated Shipping | - | - | - | $0.00 | - |
| **Total** | | | | **$25.23** | |

# Firmware: 
- I modified the firmware in the midi-keypad guide using ChatGPT. 

# Schematic
<img width="1224" height="678" alt="image" src="https://github.com/user-attachments/assets/9629754d-f965-4dfa-9380-9ee35f177a5b" />

# PCB
**A large PCB with dimensions of (140 mm × 90 mm)**
<img width="791" height="581" alt="image" src="https://github.com/user-attachments/assets/48860cd7-26f8-4eba-88ae-b927b5b72551" />
<img width="1089" height="763" alt="image" src="https://github.com/user-attachments/assets/0e966227-c89f-4517-ae56-df0d8d1b9298" />


**A smaller version designed to fit within a 100 × 100 mm board**
<img width="870" height="809" alt="image" src="https://github.com/user-attachments/assets/163933ce-9219-46dd-989a-50689c66cc86" />
<img width="1675" height="895" alt="image" src="https://github.com/user-attachments/assets/756a1d04-5b59-4cc5-a69e-c7e67302a147" />
