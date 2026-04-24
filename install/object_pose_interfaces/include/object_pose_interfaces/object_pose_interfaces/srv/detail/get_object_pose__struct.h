// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from object_pose_interfaces:srv/GetObjectPose.idl
// generated code does not contain a copyright notice

#ifndef OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_H_
#define OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'camera_type'
// Member 'class_label'
// Member 'serial_number'
#include "rosidl_runtime_c/string.h"

/// Struct defined in srv/GetObjectPose in the package object_pose_interfaces.
typedef struct object_pose_interfaces__srv__GetObjectPose_Request
{
  rosidl_runtime_c__String camera_type;
  rosidl_runtime_c__String class_label;
  rosidl_runtime_c__String serial_number;
} object_pose_interfaces__srv__GetObjectPose_Request;

// Struct for a sequence of object_pose_interfaces__srv__GetObjectPose_Request.
typedef struct object_pose_interfaces__srv__GetObjectPose_Request__Sequence
{
  object_pose_interfaces__srv__GetObjectPose_Request * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} object_pose_interfaces__srv__GetObjectPose_Request__Sequence;


// Constants defined in the message

// Include directives for member types
// Member 'class_label'
// Member 'camera_name'
// Member 'serial_number'
// Member 'axis'
// Member 'error_message'
// already included above
// #include "rosidl_runtime_c/string.h"
// Member 'center'
#include "geometry_msgs/msg/detail/point__struct.h"

/// Struct defined in srv/GetObjectPose in the package object_pose_interfaces.
typedef struct object_pose_interfaces__srv__GetObjectPose_Response
{
  bool success;
  rosidl_runtime_c__String class_label;
  rosidl_runtime_c__String camera_name;
  rosidl_runtime_c__String serial_number;
  rosidl_runtime_c__String axis;
  geometry_msgs__msg__Point center;
  rosidl_runtime_c__String error_message;
} object_pose_interfaces__srv__GetObjectPose_Response;

// Struct for a sequence of object_pose_interfaces__srv__GetObjectPose_Response.
typedef struct object_pose_interfaces__srv__GetObjectPose_Response__Sequence
{
  object_pose_interfaces__srv__GetObjectPose_Response * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} object_pose_interfaces__srv__GetObjectPose_Response__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_H_
