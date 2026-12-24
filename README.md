# Volume-Media-Control-
Project to link an arduino and sensors to control windows volume, audio channel. Uses like Arduino IDE and python combo idk anymore


also to get me used to documenting through github, store versions, process behind problem-solutions so i can set it up on another pc etc


I went with using a esp8266 board cuz it's what i had on hand
planned stages:
1. set up arduino code to send serial commands to com ports
2. set up python script to read com port and interface with windows audio
3. integrate it with auto connect wifi so i dont have to plug in to use this

arduino micro would work for basic volume control but individual media is different, and coulnd't switch audio output channels with a button
arduino nano would work but have to be plugged into pc
hence either esp8266 or esp32. idk if i want bluetooth which is why i havent switched to esp32 yet. i could code python directly onto esp32... perhaps for a later phase

there was an error with putting in pycaw and idk exactly how i fixed it but pip install wasnt fixing it and i had to put in a command into the pycharm terminal to have it use the correct version i dont remember
