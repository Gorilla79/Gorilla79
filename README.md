<p><img src="assets/header.svg" width="100%" alt="Dongsup Lee, Autonomous Robotics Engineer. A robot explores a building and maps it with LiDAR."></p>

<p align="center">
<a href="https://www.youtube.com/@Gorilla_79"><img src="https://img.shields.io/badge/YouTube-C4302B?style=flat-square&logo=youtube&logoColor=white" alt="YouTube"></a>
<a href="https://orcid.org/0009-0003-0328-5742"><img src="https://img.shields.io/badge/ORCID-7FA51C?style=flat-square&logo=orcid&logoColor=white" alt="ORCID"></a>
<a href="https://gorilla79.github.io/go2-3d-mapping/"><img src="https://img.shields.io/badge/Go2--3D%20Mapping-1F7A74?style=flat-square&logo=githubpages&logoColor=white" alt="Go2-3D Mapping"></a>
<a href="https://github.com/Gorilla79/Gorilla79/actions/workflows/profile.yml"><img src="https://github.com/Gorilla79/Gorilla79/actions/workflows/profile.yml/badge.svg" alt="Update profile workflow status"></a>
</p>

👋 I build robots that find their own position in unfamiliar buildings and move safely around people. My work covers LiDAR and camera localization, SLAM, and human-aware navigation on quadruped and wheeled robots.

🏫 **Researcher, AI Robotics Lab, Dong-eui University**, and M.S. student in Artificial Intelligence

> [!NOTE]
> **Now working on** indoor global localization for a quadruped robot, the topic of my master's thesis.

<p align="center"><a href="#-core-navigation-and-slam">Core</a> &nbsp;•&nbsp; <a href="#-related-perception-and-human-robot-interaction">Related</a> &nbsp;•&nbsp; <a href="#-more-projects">More</a> &nbsp;•&nbsp; <a href="#-tech-stack">Tech stack</a> &nbsp;•&nbsp; <a href="#-recently-updated">Recent</a></p>

<p><img src="assets/focus.svg" width="100%" alt="Focus areas. Localization and SLAM: 3D LiDAR-inertial mapping, indoor global localization, UWB relative positioning. Autonomous navigation: pedestrian-aware path planning, coverage patrol planning, human following. Perception and digital twin: object detection and pose, on-board inference on Jetson, Isaac Sim integration."></p>

## 🧩 How the projects fit together

```mermaid
flowchart LR
    S["📷 Sensors<br/>LiDAR, IMU, RGB-D"] --> M["🗺️ Mapping and localization<br/>Go2-3D Mapping<br/>Go2 LiDAR SLAM"]
    S --> P["🔍 Perception<br/>Weapon Pose Detection<br/>Person detection"]
    M --> N["🧭 Navigation<br/>VLM-ASFM Navigation<br/>SentinelGuard AMR"]
    P --> N
    N --> R["🐕 Robot<br/>Unitree Go2, AMR"]
    M --> T["🖥️ Digital twin<br/>Isaac Sim, web viewer"]
    P --> T
    classDef a fill:#16304C,stroke:#8FC7FF,color:#fff
    classDef b fill:#163A33,stroke:#8FE3B8,color:#fff
    classDef c fill:#2A2850,stroke:#C9B3FF,color:#fff
    classDef d fill:#4A3726,stroke:#FFC48A,color:#fff
    class M a
    class N b
    class P,T c
    class S,R d
```

Projects below are sorted by how closely they relate to autonomous navigation.

## 🥇 Core: navigation and SLAM

<table>
<tr>
<td width="50%" valign="top">
<a href="https://gorilla79.github.io/go2-3d-mapping/"><img src="assets/mapping.jpg" width="100%" alt="Indoor maps by a quadruped"></a>
<h3><a href="https://github.com/Gorilla79/go2-3d-mapping">🗺️ Go2-3D Mapping</a></h3>
17 indoor 3D maps recorded with a Unitree Go2 and a Hesai XT16. View them in the browser and convert them to 2D floor plans.<br><br>
<code>FAST-LIO</code> <code>LIO-SAM</code> <code>Three.js</code><br><br>
🔗 <b><a href="https://gorilla79.github.io/go2-3d-mapping/">Open the live maps</a></b>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/VLM_ASFM_depth_code"><img src="assets/vlm-asfm.jpg" width="100%" alt="Socially aware navigation"></a>
<h3><a href="https://github.com/Gorilla79/VLM_ASFM_depth_code">🚶 VLM-ASFM Navigation</a></h3>
A social force model keeps distance while a vision-language model reads the scene. Tested in 3 scenarios on a real quadruped.<br><br>
<code>VLM</code> <code>YOLOv8</code> <code>RealSense</code><br><br>
📄 <b>First author, IEIE Summer Conference 2025</b>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/go2_hesai_xt16_fast_lio"><img src="assets/lidar-slam.jpg" width="100%" alt="LiDAR SLAM and people"></a>
<h3><a href="https://github.com/Gorilla79/go2_hesai_xt16_fast_lio">📡 Go2 LiDAR SLAM</a></h3>
A ROS 2 workspace that runs FAST-LIO on the Go2, with a node that finds people in the point cloud and draws 3D boxes.<br><br>
<code>ROS 2</code> <code>FAST-LIO</code> <code>Clustering</code><br><br>
💻 <a href="https://github.com/Gorilla79/go2_hesai_xt16_fast_lio/blob/HEAD/src/lidar_3d_bbox/lidar_3d_bbox/lidar_3d_bbox_node.py">Person detection node</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/SentinerGurad-AMR"><img src="assets/sentinelguard.jpg" width="100%" alt="Patrol beyond CCTV"></a>
<h3><a href="https://github.com/Gorilla79/SentinerGurad-AMR">🛡️ SentinelGuard AMR</a></h3>
A campus patrol robot that covers whole areas to reduce blind spots, monitored through a digital twin.<br><br>
<code>ROS</code> <code>SLAM</code> <code>Coverage Planning</code><br><br>
🏆 <b>Excellent Paper Award, KIIT 2024</b><br>🎬 <a href="https://www.youtube.com/watch?v=TN5D4p05WqA">Demo video</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://gorilla79.github.io/wvn-paper-review/"><img src="assets/wvn-review.jpg" width="100%" alt="Grass is not a wall"></a>
<h3><a href="https://github.com/Gorilla79/wvn-paper-review">🌿 Wild Visual Navigation Review</a></h3>
An interactive review of WVN and its 44 references, with a research map and a step-by-step pipeline simulator.<br><br>
<code>DINO</code> <code>STEGO</code> <code>Self-Supervision</code><br><br>
🔗 <b><a href="https://gorilla79.github.io/wvn-paper-review/">Open the review</a></b> (Korean)
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/probabilistic-robotics-hub"><img src="assets/probabilistic-robotics.jpg" width="100%" alt="Probabilistic Robotics lecture series"></a>
<h3><a href="https://github.com/Gorilla79/probabilistic-robotics-hub">🎓 Probabilistic Robotics</a></h3>
18 lecture videos and 19 interactive chapters, from Bayes filters to SLAM and exploration.<br><br>
<code>Kalman Filter</code> <code>MCL</code> <code>SLAM</code><br><br>
📚 Lecture series (Korean)
</td>
</tr>
</table>

## 🥈 Related: perception and human-robot interaction

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/Weapon_Pose_Detection"><img src="assets/pose.jpg" width="100%" alt="Who holds the weapon?"></a>
<h3><a href="https://github.com/Gorilla79/Weapon_Pose_Detection">🔍 Weapon Pose Detection</a></h3>
Finds hands from human pose and checks only the area around them, so the robot can tell who is carrying a weapon.<br><br>
<code>YOLOv8-Pose</code> <code>Jetson</code> <code>Isaac Sim</code><br><br>
📄 <b>First author, KCI journal paper 2026</b>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Gorilla79/Unitree_go2_human_following"><img src="assets/human-following.jpg" width="100%" alt="Follow the person"></a>
<h3><a href="https://github.com/Gorilla79/Unitree_go2_human_following">🐕 Go2 Human Following</a></h3>
Tracks a person with a depth camera and pose estimation, then drives the quadruped to follow.<br><br>
<code>ROS 2</code> <code>YOLO Pose</code> <code>Unitree SDK2</code><br><br>
🎬 Test recordings in the repository
</td>
</tr>
</table>

| Repository | What it does |
|:--|:--|
| 🖥️ [Go2 Web Digital Twin](https://github.com/Gorilla79/robot-operation-platform) | Read-only web view of Go2 sensors and state |
| 🧊 [Go2 and Isaac Sim](https://github.com/Gorilla79/Unitree_go2_isaac_sim) | Sends joint states and detected people to Isaac Sim |
| ✂️ [SAM 2 Point Clouds](https://github.com/Gorilla79/SAM2_pointcloud) | Applies SAM 2 masks to RealSense point clouds |
| 🎙️ [Go2 Voice Control](https://github.com/Gorilla79/unitree_go2_voice_control) | Turns voice commands into robot motion |

## 🥉 More projects

<details>
<summary><b>🧭 Planning experiments</b></summary>
<br>

| Repository | What it does |
|:--|:--|
| [Grid maps from SLAM](https://github.com/Gorilla79/grid_map) | Converts SLAM maps to grids for planning |
| [A* path planning](https://github.com/Gorilla79/path_planning) | Plans paths between waypoints with A* |
| [Manual path drawing](https://github.com/Gorilla79/path_drawing) | Lets a user draw a path on the map |

</details>

<details>
<summary><b>🦾 Manipulation</b></summary>
<br>

<a href="https://github.com/Gorilla79/so-arm_visualization_and_moveit"><img src="assets/so-arm.jpg" width="420" alt="Pick and place with SO-ARM"></a>

| Repository | What it does |
|:--|:--|
| [SO-ARM MoveIt 2](https://github.com/Gorilla79/so-arm_visualization_and_moveit) | Pick-and-place demo with ROS 2 Humble and MoveIt 2 |
| [ZEUS Parcel Handling](https://github.com/Gorilla79/Zeus) | Vision-based parcel pickup, R-BIZ Challenge 2023 |

</details>

<details>
<summary><b>💡 Other builds</b></summary>
<br>

| Repository | What it does |
|:--|:--|
| [HandWave Pro](https://github.com/Gorilla79/HandWave_Pro) | Sign language recognition |
| [Smart Glasses](https://github.com/Gorilla79/Smart-Glass-Info) | Hardware parts and 3D models |
| [Remote YOLO](https://github.com/Gorilla79/udp_streaming_yolo) | Streams camera images over UDP and runs YOLO on a PC |

</details>

## 🧰 Tech stack

<table>
<tr><td><b>🤖 Robotics</b></td><td><img src="https://img.shields.io/badge/ROS%202-22314E?style=flat-square&logo=ros&logoColor=white" alt="ROS 2"> <img src="https://img.shields.io/badge/Nav2-3B7DD8?style=flat-square" alt="Nav2"> <img src="https://img.shields.io/badge/MoveIt%202-5B4B9A?style=flat-square" alt="MoveIt 2"> <img src="https://img.shields.io/badge/FAST--LIO-2F6F7E?style=flat-square" alt="FAST-LIO"> <img src="https://img.shields.io/badge/LIO--SAM-2F6F7E?style=flat-square" alt="LIO-SAM"> <img src="https://img.shields.io/badge/AMCL-2F6F7E?style=flat-square" alt="AMCL"></td></tr>
<tr><td><b>🧠 AI and vision</b></td><td><img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"> <img src="https://img.shields.io/badge/YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white" alt="YOLO"> <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV"> <img src="https://img.shields.io/badge/SAM%202-0467DF?style=flat-square&logo=meta&logoColor=white" alt="SAM 2"> <img src="https://img.shields.io/badge/VLM-6B5B95?style=flat-square" alt="VLM"></td></tr>
<tr><td><b>🧪 Simulation</b></td><td><img src="https://img.shields.io/badge/Isaac%20Sim-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="Isaac Sim"> <img src="https://img.shields.io/badge/Isaac%20Lab-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="Isaac Lab"> <img src="https://img.shields.io/badge/Gazebo-F58113?style=flat-square&logo=gazebo&logoColor=white" alt="Gazebo"></td></tr>
<tr><td><b>⌨️ Languages</b></td><td><img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++"> <img src="https://img.shields.io/badge/C%23-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt="C#"></td></tr>
<tr><td><b>🔧 Hardware</b></td><td><img src="https://img.shields.io/badge/Unitree%20Go2-3A3F4B?style=flat-square" alt="Unitree Go2"> <img src="https://img.shields.io/badge/TurtleBot3-3A3F4B?style=flat-square" alt="TurtleBot3"> <img src="https://img.shields.io/badge/Jetson-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="Jetson"> <img src="https://img.shields.io/badge/Hesai%20XT16-3A3F4B?style=flat-square" alt="Hesai XT16"> <img src="https://img.shields.io/badge/RealSense-0068B5?style=flat-square" alt="RealSense"></td></tr>
<tr><td><b>🛠️ Tools</b></td><td><img src="https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white" alt="Ubuntu"> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker"> <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions"></td></tr>
</table>

## 🔄 Recently updated

<!-- recent:start -->
| Repository | Language | Last push |
|:--|:--|:--|
| [go2-3d-mapping](https://github.com/Gorilla79/go2-3d-mapping) | HTML | 2026-12-29 |
| [probabilistic-robotics-hub](https://github.com/Gorilla79/probabilistic-robotics-hub) | HTML | 2026-12-03 |
| [robot-operation-platform](https://github.com/Gorilla79/robot-operation-platform) | Python | 2026-09-06 |
| [so-arm_visualization_and_moveit](https://github.com/Gorilla79/so-arm_visualization_and_moveit) | Python | 2026-07-10 |
| [go2_hesai_xt16_fast_lio](https://github.com/Gorilla79/go2_hesai_xt16_fast_lio) | C++ | 2026-06-26 |
<!-- recent:end -->

<sub>⚙️ This list is refreshed every week by a [GitHub Actions workflow](.github/workflows/profile.yml).</sub>
