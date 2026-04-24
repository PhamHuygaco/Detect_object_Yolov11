# object_pose_service

ROS 2 service node for real-time 3D object pose estimation using Intel RealSense depth cameras and YOLOv8 instance segmentation.

Detects **medical boxes**, **blocks (packs)**, and **bottles** — returns their 3D center position in the robot's `base_link` frame, ready for motion planning and grasping.

## Architecture

```
┌──────────────────────────────────────────────────────────────────────┐
│                        perception_node.py                            │
│                                                                      │
│  Service: /get_object_pose                                           │
│  ┌────────────┐    ┌──────────────┐    ┌─────────────────────┐       │
│  │  RealSense  │───▶│  YOLO v8     │───▶│  Pose Estimator     │      │
│  │  Camera(s)  │    │  Detector    │    │  (per-object type)  │      │
│  └────────────┘    └──────────────┘    └─────────┬───────────┘      │
│                                                   │                  │
│                              ┌────────────────────▼──────────────┐   │
│                              │  Transform Chain                  │   │
│                              │  1. deproject  → camera frame     │   │
│                              │  2. extrinsic  → tf_end_frame     │   │
│                              │  3. TF lookup  → base_link        │   │
│                              └───────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────────┘
```

## Transform Chain

Every detected object goes through a 3-step coordinate transform:

```
pixel (u,v) + depth
        │
        ▼  deproject()
  camera optical frame
        │
        ▼  T_cam_to_robot (4×4 matrix from calibration)
  tf_end_frame (e.g. forearm_r)
        │
        ▼  TF lookup (robot_state_publisher)
  base_link                     ← final output for controller
```

## Cameras

| Name | Model | Serial | Mount | Extrinsic |
|------|-------|--------|-------|-----------|
| D455 TOP | D455 | `333422300988` | Fixed above workspace | Not calibrated yet |
| D405 RIGHT | D405 | `409122274843` | Right forearm | ✅ Calibrated |
| D405 LEFT | D405 | `409122273208` | Left forearm | ❌ TODO |

## Supported Objects

| Object | Label | Top Camera | In-Hand Camera |
|--------|-------|-----------|----------------|
| Medical Box | `medical_box` | Corner detection + RANSAC plane | RANSAC plane fit + corners |
| Medical Box Small | `medical_box_small` | Corner detection + RANSAC plane | RANSAC plane fit + corners |
| Block (any) | `block` | Contour moments + RANSAC depth | Moments + point cloud |
| Block 1 | `block1` | Contour moments + RANSAC depth | Moments + point cloud |
| Block 2 | `block2` | Contour moments + RANSAC depth | Moments + point cloud |
| Saline Bottle | `saline_bottle` | Ellipse fit + edge-ring depth | PCA axis + body segmentation |

## Installation

```bash
# ROS 2 dependencies
sudo apt install ros-${ROS_DISTRO}-tf2-ros ros-${ROS_DISTRO}-tf2-tools
sudo apt install ros-${ROS_DISTRO}-librealsense2

# Python dependencies
pip install ultralytics opencv-python numpy pyyaml

# Build
cd ~/ros2_ws/src
git clone <repo-url> object_pose_service
cd ~/ros2_ws
colcon build --packages-select object_pose_service object_pose_interfaces
source install/setup.bash
```

## Run

### Step 1 — Launch perception node

```bash
ros2 launch object_pose_service perception.launch.py
```

### Step 2 — Call service

```bash
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: '<CAMERA>', class_label: '<OBJECT>', serial_number: '<SERIAL>'}"
```

---

### TOP camera — D455 (`333422300988`)

```bash
# Medical box
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'medical_box', serial_number: '333422300988'}"

# Medical box small
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'medical_box_small', serial_number: '333422300988'}"

# Block
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'block', serial_number: '333422300988'}"

# Block 1
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'block1', serial_number: '333422300988'}"

# Block 2
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'block2', serial_number: '333422300988'}"

# Saline bottle
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'top', class_label: 'saline_bottle', serial_number: '333422300988'}"
```

### RIGHT in-hand camera — D405 (`409122274843`)

```bash
# Medical box
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'medical_box', serial_number: '409122274843'}"

# Medical box small
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'medical_box_small', serial_number: '409122274843'}"

# Block
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block', serial_number: '409122274843'}"

# Block 1
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block1', serial_number: '409122274843'}"

# Block 2
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block2', serial_number: '409122274843'}"

# Saline bottle
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'saline_bottle', serial_number: '409122274843'}"
```

### LEFT in-hand camera — D405 (`409122273208`)

```bash
# Medical box
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'medical_box', serial_number: '409122273208'}"

# Medical box small
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'medical_box_small', serial_number: '409122273208'}"

# Block
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block', serial_number: '409122273208'}"

# Block 1
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block1', serial_number: '409122273208'}"

# Block 2
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'block2', serial_number: '409122273208'}"

# Saline bottle
ros2 service call /get_object_pose object_pose_interfaces/srv/GetObjectPose \
  "{camera_type: 'inhand', class_label: 'saline_bottle', serial_number: '409122273208'}"
```

## Service Interface

**Request:**

| Field | Type | Description |
|-------|------|-------------|
| `camera_type` | string | `top`, `inhand`, `inhand_cam_left`, `inhand_cam_right` |
| `class_label` | string | `medical_box`, `medical_box_small`, `block`, `block1`, `block2`, `saline_bottle` |
| `serial_number` | string | Camera serial number |

**Response:**

| Field | Type | Description |
|-------|------|-------------|
| `success` | bool | Whether detection + estimation succeeded |
| `center` | Point | 3D position (x, y, z) in output frame |
| `axis` | string | TF frame name of the output coordinates |
| `class_label` | string | Detected object label |
| `camera_name` | string | Camera that produced the result |
| `error_message` | string | Error details if `success=false` |

## Configuration

All configuration is in `config/cameras.yaml`.

### Camera Extrinsic Calibration

```yaml
inhand_cam_right:
  use_extrinsic: true
  tf_end_frame: "forearm_r"       # T_cam_to_robot outputs to this frame
  tf_base_frame: "base_link"      # final output frame (via TF lookup)
  T_cam_to_robot:                 # 4×4 from hand-eye calibration
    - [-0.99958,  -0.00646,  0.02825, -0.01039]
    - [-0.02804,  -0.03109, -0.99912, -0.22020]
    - [ 0.00734,  -0.99950,  0.03089,  0.12231]
    - [ 0.0,       0.0,      0.0,      1.0    ]
```

### Pose Estimator Parameters

```yaml
pose_medical_box:
  ransac_iters: 50
  ransac_iters_inhand: 80
  ransac_tol_m: 0.003
  ransac_tol_inhand_m: 0.006
  corner_quality_top: 0.20
  corner_margin_px: 5

pose_bottle:
  cap_ratio: 0.12
  bottom_ratio: 0.08
  edge_depth_band_px: 8
  edge_band_scale: 0.04

pose_block:
  depth_inlier_tol_m: 0.020
  depth_zscore_thresh: 2.5
```

## Debugging

### Check TF Tree

```bash
ros2 run tf2_tools view_frames
ros2 run tf2_ros tf2_echo base_link forearm_r
```

### Common Issues

| Symptom | Cause | Fix |
|---------|-------|-----|
| `base_link does not exist` | robot_state_publisher not running | Launch robot driver first |
| `frame=forearm_r` in response | TF lookup failed | Fix TF tree, check URDF |
| `grab failed` | Camera disconnected | Check `rs-enumerate-devices` |
| `not found. Detected: [...]` | Label mismatch | Check `label_routing` in yaml |

### Test Without TF (temporary)

```bash
ros2 run tf2_ros static_transform_publisher 0 0 0 0 0 0 base_link forearm_r
```

## License

See LICENSE file.
