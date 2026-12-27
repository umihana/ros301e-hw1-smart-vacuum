# ROS301E – Smart Vacuum Cleaner – HW2 (branch `hw2`)

HW2: robot model (Xacro), Gazebo with lidar + camera, keyboard control, TF, RViz2.
HW1 is on branch `main` (unchanged).

## Versions
Ubuntu 22.04 · ROS 2 Humble · Gazebo Fortress 6.18

## Install
```bash
sudo apt install ros-humble-ros-gz ros-humble-xacro ros-humble-teleop-twist-keyboard ros-humble-tf2-tools xterm
```

## Build
```bash
cd ~/vacuum_ws
colcon build
source install/setup.bash
```

## Run
```bash
ros2 launch smart_vacuum_gazebo sim.launch.py speed:=0.3 turn:=1.2
```
Arguments: `use_camera` (true), `rviz` (true), `speed` (0.2), `turn` (0.8)

Model only: `ros2 launch smart_vacuum_gazebo display.launch.py`

## Keys
Click into the xterm window first.

| Key | Motion |
|---|---|
| `i` / `,` | forward / backward |
| `j` / `l` | turn left / right |
| `J` / `L` | sideways left / right |
| `k` | stop |

## Screenshots
![gazebo](docs/v1_gazebo.png)
![rviz](docs/v1_rviz.png)
![tf](docs/v2_tf_tree.png)
![graph](docs/v4_rqt_graph.png)

## Video
[compressed-ezgif.com-video-compressor.webm](https://github.com/user-attachments/assets/49cfd635-d5d1-47dc-bcce-33597348f954)

