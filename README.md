<p><img src="assets/header.svg" width="100%" alt="Dongsup Lee, Autonomous Robotics Engineer. A robot explores a building and maps it with LiDAR."></p>

I build robots that find their own position in unfamiliar buildings and move safely around people.<br>
My work covers LiDAR and camera localization, SLAM, and human-aware navigation on quadruped and wheeled robots.

**Researcher, AI Robotics Lab, Dong-eui University**<br>
M.S. student in Artificial Intelligence

[YouTube](https://www.youtube.com/@Gorilla_79) &nbsp;|&nbsp; [ORCID](https://orcid.org/0009-0003-0328-5742) &nbsp;|&nbsp; [Go2-3D Mapping](https://gorilla79.github.io/go2-3d-mapping/)

## Focus

| 📍 Localization and SLAM | 🧭 Autonomous Navigation | 👁️ Perception and Digital Twin |
|:--|:--|:--|
| 3D LiDAR-inertial mapping<br>Indoor global localization<br>UWB relative positioning | Pedestrian-aware path planning<br>Coverage patrol planning<br>Human following | Object detection and pose estimation<br>On-board inference on Jetson<br>Isaac Sim integration |

## Featured Projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://gorilla79.github.io/go2-3d-mapping/"><img src="assets/mapping.jpg" width="100%" alt="Indoor maps by a quadruped"></a>
<h3><a href="https://github.com/Gorilla79/go2-3d-mapping">Go2-3D Mapping</a></h3>
17 indoor 3D maps recorded with a Unitree Go2 and a Hesai XT16. View them in the browser and convert them to 2D floor plans.<br><br>
<code>FAST-LIO</code> <code>LIO-SAM</code> <code>Three.js</code><br><br>
<b><a href="https://gorilla79.github.io/go2-3d-mapping/">Open the live maps</a></b>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/VLM_ASFM_depth_code"><img src="assets/vlm-asfm.jpg" width="100%" alt="Socially aware navigation"></a>
<h3><a href="https://github.com/Gorilla79/VLM_ASFM_depth_code">VLM-ASFM Navigation</a></h3>
A social force model keeps distance while a vision-language model reads the scene. Tested in 3 scenarios on a real quadruped.<br><br>
<code>VLM</code> <code>YOLOv8</code> <code>RealSense</code> <code>Unitree Go2</code><br><br>
<b>First author, IEIE Summer Conference 2025</b>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/Weapon_Pose_Detection"><img src="assets/pose.jpg" width="100%" alt="Who holds the weapon?"></a>
<h3><a href="https://github.com/Gorilla79/Weapon_Pose_Detection">Weapon Pose Detection</a></h3>
Finds hands from human pose and checks only the area around them, so the robot can tell who is carrying a weapon.<br><br>
<code>YOLOv8-Pose</code> <code>Jetson</code> <code>Isaac Sim</code><br><br>
<b>First author, KCI journal paper 2026</b>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/SentinerGurad-AMR"><img src="assets/sentinelguard.jpg" width="100%" alt="Patrol beyond CCTV"></a>
<h3><a href="https://github.com/Gorilla79/SentinerGurad-AMR">SentinelGuard AMR</a></h3>
A campus patrol robot that covers whole areas to reduce blind spots, monitored through a digital twin.<br><br>
<code>ROS</code> <code>SLAM</code> <code>Coverage Planning</code> <code>Isaac Sim</code><br><br>
<b>Excellent Paper Award, KIIT 2024</b>, <a href="https://www.youtube.com/watch?v=TN5D4p05WqA">demo video</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/so-arm_visualization_and_moveit"><img src="assets/so-arm.jpg" width="100%" alt="Pick and place"></a>
<h3><a href="https://github.com/Gorilla79/so-arm_visualization_and_moveit">SO-ARM MoveIt 2</a></h3>
A documented workspace that goes from robot description to an automatic pick-and-place demo in simulation.<br><br>
<code>ROS 2 Humble</code> <code>MoveIt 2</code> <code>RViz</code>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/probabilistic-robotics-hub"><img src="assets/probabilistic-robotics.jpg" width="100%" alt="Probabilistic Robotics lecture series"></a>
<h3><a href="https://github.com/Gorilla79/probabilistic-robotics-hub">Probabilistic Robotics</a></h3>
18 lecture videos and 19 interactive chapters in Korean, from Bayes filters to SLAM and exploration.<br><br>
<code>Kalman Filter</code> <code>MCL</code> <code>SLAM</code> <code>POMDP</code>
</td>
</tr>
</table>

## Tech Stack

| Area | Tools |
|:--|:--|
| **Robotics** | `ROS 2` `ROS` `Nav2` `MoveIt 2` `FAST-LIO` `LIO-SAM` `AMCL` |
| **Vision and AI** | `PyTorch` `YOLO` `VLM` `SAM 2` `OpenCV` |
| **Simulation** | `Isaac Sim` `Isaac Lab` `Gazebo` |
| **Languages** | `Python` `C++` `C#` |
| **Hardware** | `Unitree Go2` `TurtleBot3` `TurtleBot4` `Jetson` `Hesai XT16` `RealSense` |

## More Work

- **Quadruped (Go2)**: [FAST-LIO setup](https://github.com/Gorilla79/go2_hesai_xt16_fast_lio), [human following](https://github.com/Gorilla79/Unitree_go2_human_following), [Isaac Sim bridge](https://github.com/Gorilla79/Unitree_go2_isaac_sim), [voice control](https://github.com/Gorilla79/unitree_go2_voice_control)
- **Mapping and planning**: [grid maps from SLAM](https://github.com/Gorilla79/grid_map), [A* path planning](https://github.com/Gorilla79/path_planning), [manual path drawing](https://github.com/Gorilla79/path_drawing)
- **Perception**: [SAM 2 point clouds](https://github.com/Gorilla79/SAM2_pointcloud), [weapon detector training](https://github.com/Gorilla79/weapon_dataset), [remote YOLO over UDP](https://github.com/Gorilla79/udp_streaming_yolo)
