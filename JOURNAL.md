---
title: "mmWave Radar Fall Detection Device "
github: "https://github.com/engineeringmaxxing/Radar"
description: "Utilising an advanced mmWave Radar chip to generate an estimated projection of the human body to prevent falls.\nI am building this as current surveillance systems in aged care capture audio and video in a manner that is an invasion of privacy for those in aged care facilities. Hopefully by creating this, it can serve as a pioneering technology in  the fall-detection space."
created_at: "2026-11-17"
total_time: "32h"
---

# November 17, 2026: November 18th, 2026: Architected the system
<!-- fabricate:entry 3336 -->

Today, I worked on planning the system architecture for a human movement monitoring platform that utilises millimetre-wave (mmWave) radar technology.

I discerned a problem: cameras are incredibly INVASIVE - especially in aged care settings where people are trying to live peacefully without having video and audio taped. My solution? Researching the logistics of different radar development platforms, evaluating their suitability for tracking human movement, and investigating these fall-like events. No cameras. No wearable devices.

After comparing several options, I selected the Texas Instruments IWR6843ISK-ODS, a 60 GHz FMCW radar development board capable of producing 3D point-cloud measurements. I chose this platform because it provides access to more detailed spatial and motion information than conventional presence-detection sensors.

In addition to this, I investigated different mounting configurations - particularly the differences between ceiling-mounted and wall-mounted arrangements. From what I could deduce, one of the primary challenges was determining how reliably the radar could observe movement close to the floor, especially when furniture and other obstacles partially obstruct its field of view. Ultimately, I opted for the ceiling mounted configuration. 

For processing, I selected a Raspberry Pi 5 (8GB) to handle radar data acquisition, local processing, experimental logging and eventually a real-time visualisation interface. It also provides a basis for future expansion! By having this component as a "super-computer" or a "hub", the aim is to use the current components as a basis for what the technology could look like when the coverage is increased across larger buildings/structures per se. 

I established the initial hardware requirements and began planning a custom 3D-printed enclosure and adjustable mounting system. These components will allow me to test different sensor orientations while maintaining consistent mounting geometry.

Finally, I created the GitHub repository to document the project architecture, research objectives and development roadmap.
![](https://fabricate.hackclub-assets.com/ed7869b7f498306c975a8739df1d48120d279f6c8a1c91747294ac29f0204297/image-png/image.png)

**Total time spent: 5h**

# November 27, 2026: Started to architect the code required for the project
<!-- fabricate:entry 4045 -->

This was really difficult for an amateur programmer like myself... I had to develop an understanding of TI's (Texas Instruments) UART protocol as well as learning the serial acquisition and recording components. I drafted up some sample code and experimented with potential avenues to go down -  I ended up drafting some code outside of the GitHub repository as I didn't end up finishing it to a degree that I was impressed with. The manual had almost everything I needed to start with but once more, it was a MASSIVE struggle. I look to tomorrow to progress further into binary packet and TLV decoding.


![](https://fabricate.hackclub-assets.com/aeb5476e437ce668b78420d30a3824bb7150d74033e8d816f6bceb8a6c6ed018/image-png/image.png)

**Total time spent: 15h**

# November 28, 2026: Architected more of the code for the system
<!-- fabricate:entry 4107 -->

I finished the binary packet and TLV decoding, and a bunch of my errors solely came from me misinterpreting the data I had to input for these respective systems. I kept on running the code and it returned unfamiliar errors that I had not seen up until this point as I have been dealing with complex topics that I haven't had the opportunity to grasp until now. After looking over the content again, I realised that it was a trivial issue and I quickly rectified it. 

![](https://fabricate.hackclub-assets.com/e87fd574ba8da3a5dca9fae5c4104990ac9f76a5018fccab15617b272405526f/image-png/image.png)

---
title: "mmWave Radar Fall Detection Device "
github: "https://github.com/engineeringmaxxing/Radar"
description: "Utilising an advanced mmWave Radar chip to generate an estimated projection of the human body to prevent falls.\nI am building this as current surveillance systems in aged care capture audio and video in a manner that is an invasion of privacy for those in aged care facilities. Hopefully by creating this, it can serve as a pioneering technology in  the fall-detection space."
created_at: "2026-11-17"
total_time: "70h"
---

# November 17, 2026: November 18th, 2026: Architected the system
<!-- fabricate:entry 3336 -->

Today, I worked on planning the system architecture for a human movement monitoring platform that utilises millimetre-wave (mmWave) radar technology.

I discerned a problem: cameras are incredibly INVASIVE - especially in aged care settings where people are trying to live peacefully without having video and audio taped. My solution? Researching the logistics of different radar development platforms, evaluating their suitability for tracking human movement, and investigating these fall-like events. No cameras. No wearable devices.

After comparing several options, I selected the Texas Instruments IWR6843ISK-ODS, a 60 GHz FMCW radar development board capable of producing 3D point-cloud measurements. I chose this platform because it provides access to more detailed spatial and motion information than conventional presence-detection sensors.

In addition to this, I investigated different mounting configurations - particularly the differences between ceiling-mounted and wall-mounted arrangements. From what I could deduce, one of the primary challenges was determining how reliably the radar could observe movement close to the floor, especially when furniture and other obstacles partially obstruct its field of view. Ultimately, I opted for the ceiling mounted configuration. 

For processing, I selected a Raspberry Pi 5 (8GB) to handle radar data acquisition, local processing, experimental logging and eventually a real-time visualisation interface. It also provides a basis for future expansion! By having this component as a "super-computer" or a "hub", the aim is to use the current components as a basis for what the technology could look like when the coverage is increased across larger buildings/structures per se. 

I established the initial hardware requirements and began planning a custom 3D-printed enclosure and adjustable mounting system. These components will allow me to test different sensor orientations while maintaining consistent mounting geometry.

Finally, I created the GitHub repository to document the project architecture, research objectives and development roadmap.
![](https://fabricate.hackclub-assets.com/ed7869b7f498306c975a8739df1d48120d279f6c8a1c91747294ac29f0204297/image-png/image.png)

**Total time spent: 5h**

# November 27, 2026: Started to architect the code required for the project
<!-- fabricate:entry 4045 -->

This was really difficult for an amateur programmer like myself... I had to develop an understanding of TI's (Texas Instruments) UART protocol as well as learning the serial acquisition and recording components. I drafted up some sample code and experimented with potential avenues to go down -  I ended up drafting some code outside of the GitHub repository as I didn't end up finishing it to a degree that I was impressed with. The manual had almost everything I needed to start with but once more, it was a MASSIVE struggle. I look to tomorrow to progress further into binary packet and TLV decoding.


![](https://fabricate.hackclub-assets.com/aeb5476e437ce668b78420d30a3824bb7150d74033e8d816f6bceb8a6c6ed018/image-png/image.png)

**Total time spent: 15h**

# November 28, 2026: Architected more of the code for the system
<!-- fabricate:entry 4107 -->

I finished the binary packet and TLV decoding, and a bunch of my errors solely came from me misinterpreting the data I had to input for these respective systems. I kept on running the code and it returned unfamiliar errors that I had not seen up until this point as I have been dealing with complex topics that I haven't had the opportunity to grasp until now. After looking over the content again, I realised that it was a trivial issue and I quickly rectified it. 

![](https://fabricate.hackclub-assets.com/e87fd574ba8da3a5dca9fae5c4104990ac9f76a5018fccab15617b272405526f/image-png/image.png)

I expect there'll be a LOT more code to handle - I want to start getting the CAD enclosures sorted and get this project shipped ASAP because this is being drawn out quite long...

**Total time spent: 12h**

# December 15, 2026: Finished CAD Modules
<!-- fabricate:entry 6467 -->

It's been a while since my last entry I know but it has been worthwhile nonetheless! I managed to coordinate the CAD work and produced the enclosures that will house the Radar module and the Raspberry Pi. I also spent a fair amount of time just re-visitng a bunch of the repo structure on GitHub to ensure documentation was accurate. But yeah! Pretty proud and ready for submission :)

![](https://fabricate.hackclub-assets.com/c005ffcf23e6af6aefe06a8b5492d80babe44eb3009bc05ad5b7f6bd5fb4f36b/image-png/Radar_Assembly_Exploded.png)
![](https://fabricate.hackclub-assets.com/6df530f679c4754198f1b7bccf01123c6f78231d3d5010190feea0d8de529962/image-png/Radar_Enclosure_Assembled.png)
![](https://fabricate.hackclub-assets.com/0fda8ad7afc76e516767f0a14b263bf26c909fae94c7f06d2cd5e17828135ee3/image-png/Raspberry_Pi_5_Enclosure_Isometric.png)

**Total time spent: 15h**

# December 15, 2026 (entry 2): Finished Technical Documentation and Code
<!-- fabricate:entry 6469 -->

After countless painstaking hours of grinding through relevant code, resources, and technical documentation - I finally managed to finish it all and I am ready to submit. Most of the hours went through troubleshooting as there were many libraries I was largely unfamiliar with. Reviewing it and getting some of the code to work was really rewarding and I am happy to submit my project. I can't wait to start working on the physical implementation!

![](https://fabricate.hackclub-assets.com/41472d0c101e3b06ab45006a88954e43c5d18fd09a091ff587ea64201403ad7e/image-png/image.png)

**Total time spent: 23h**


I expect there'll be a LOT more code to handle - I want to start getting the CAD enclosures sorted and get this project shipped ASAP because this is being drawn out quite long...

**Total time spent: 12h**
