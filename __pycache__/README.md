VisionAssist Glasses

VisionAssist Glasses are an assistive technology prototype designed to help visually impaired individuals navigate their environment more safely. Using ultrasonic sensors, a photoresistor, and vibration feedback, the glasses detect nearby obstacles and bright light sources, providing real-time, non-visual cues to the wearer.

📌 Features
	•	Obstacle Detection: Ultrasonic sensor measures distance to nearby objects.
	•	Light Sensitivity Detection: Photoresistor senses bright light and alerts the user.
	•	Haptic Feedback: Vibrator motors provide directional or intensity-based cues.
	•	Portable & Lightweight: Designed for wearable comfort.
	•	Low-Power Operation: Efficient components for extended use.

🛠️ Hardware Components
	•	1× Ultrasonic sensor (HC-SR04 or similar)
	•	1× Photoresistor (LDR)
	•	2× Vibration motors
	•	1× Microcontroller (Arduino Uno/Nano or similar)
	•	Resistors, wires, and breadboard/prototype PCB
	•	Battery pack (portable power source)
	•	Glasses frame (modified for mounting sensors)

⚙️ How It Works
	1.	Ultrasonic Sensor: Measures distance to obstacles in front of the user.
	•	Shorter distances trigger stronger vibration patterns.
	2.	Photoresistor: Detects changes in light intensity.
	    •	High brightness triggers a vibration alert.
        •	Low brightness triggers a different vibration alert.
	3.	Raspberry PiMicrocontroller: Processes sensor inputs and controls motors.
	4.	Vibration Motors: Provide tactile feedback to indicate danger or navigation cues.
    
 🚀 Setup & Usage
	1.	Assemble the hardware following the wiring diagram in hardware/.
	2.	Upload the Arduino code from code/ to your microcontroller.
	3.	Power on the glasses.
	4.	Wear and test in a safe environment before real-world use.

📜 License

This project is open-source under the MIT License.

🤝 Contributors
	•	Vikram Thevar – Project Lead & Developer