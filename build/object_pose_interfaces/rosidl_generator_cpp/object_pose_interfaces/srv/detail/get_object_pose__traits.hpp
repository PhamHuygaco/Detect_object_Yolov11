// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from object_pose_interfaces:srv/GetObjectPose.idl
// generated code does not contain a copyright notice

#ifndef OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__TRAITS_HPP_
#define OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "object_pose_interfaces/srv/detail/get_object_pose__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace object_pose_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetObjectPose_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: camera_type
  {
    out << "camera_type: ";
    rosidl_generator_traits::value_to_yaml(msg.camera_type, out);
    out << ", ";
  }

  // member: class_label
  {
    out << "class_label: ";
    rosidl_generator_traits::value_to_yaml(msg.class_label, out);
    out << ", ";
  }

  // member: serial_number
  {
    out << "serial_number: ";
    rosidl_generator_traits::value_to_yaml(msg.serial_number, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetObjectPose_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: camera_type
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "camera_type: ";
    rosidl_generator_traits::value_to_yaml(msg.camera_type, out);
    out << "\n";
  }

  // member: class_label
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "class_label: ";
    rosidl_generator_traits::value_to_yaml(msg.class_label, out);
    out << "\n";
  }

  // member: serial_number
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "serial_number: ";
    rosidl_generator_traits::value_to_yaml(msg.serial_number, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetObjectPose_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace object_pose_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use object_pose_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const object_pose_interfaces::srv::GetObjectPose_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  object_pose_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use object_pose_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const object_pose_interfaces::srv::GetObjectPose_Request & msg)
{
  return object_pose_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<object_pose_interfaces::srv::GetObjectPose_Request>()
{
  return "object_pose_interfaces::srv::GetObjectPose_Request";
}

template<>
inline const char * name<object_pose_interfaces::srv::GetObjectPose_Request>()
{
  return "object_pose_interfaces/srv/GetObjectPose_Request";
}

template<>
struct has_fixed_size<object_pose_interfaces::srv::GetObjectPose_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<object_pose_interfaces::srv::GetObjectPose_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<object_pose_interfaces::srv::GetObjectPose_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

// Include directives for member types
// Member 'center'
#include "geometry_msgs/msg/detail/point__traits.hpp"

namespace object_pose_interfaces
{

namespace srv
{

inline void to_flow_style_yaml(
  const GetObjectPose_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: success
  {
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << ", ";
  }

  // member: class_label
  {
    out << "class_label: ";
    rosidl_generator_traits::value_to_yaml(msg.class_label, out);
    out << ", ";
  }

  // member: camera_name
  {
    out << "camera_name: ";
    rosidl_generator_traits::value_to_yaml(msg.camera_name, out);
    out << ", ";
  }

  // member: serial_number
  {
    out << "serial_number: ";
    rosidl_generator_traits::value_to_yaml(msg.serial_number, out);
    out << ", ";
  }

  // member: axis
  {
    out << "axis: ";
    rosidl_generator_traits::value_to_yaml(msg.axis, out);
    out << ", ";
  }

  // member: center
  {
    out << "center: ";
    to_flow_style_yaml(msg.center, out);
    out << ", ";
  }

  // member: error_message
  {
    out << "error_message: ";
    rosidl_generator_traits::value_to_yaml(msg.error_message, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const GetObjectPose_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: success
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "success: ";
    rosidl_generator_traits::value_to_yaml(msg.success, out);
    out << "\n";
  }

  // member: class_label
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "class_label: ";
    rosidl_generator_traits::value_to_yaml(msg.class_label, out);
    out << "\n";
  }

  // member: camera_name
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "camera_name: ";
    rosidl_generator_traits::value_to_yaml(msg.camera_name, out);
    out << "\n";
  }

  // member: serial_number
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "serial_number: ";
    rosidl_generator_traits::value_to_yaml(msg.serial_number, out);
    out << "\n";
  }

  // member: axis
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "axis: ";
    rosidl_generator_traits::value_to_yaml(msg.axis, out);
    out << "\n";
  }

  // member: center
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "center:\n";
    to_block_style_yaml(msg.center, out, indentation + 2);
  }

  // member: error_message
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "error_message: ";
    rosidl_generator_traits::value_to_yaml(msg.error_message, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const GetObjectPose_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace object_pose_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use object_pose_interfaces::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const object_pose_interfaces::srv::GetObjectPose_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  object_pose_interfaces::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use object_pose_interfaces::srv::to_yaml() instead")]]
inline std::string to_yaml(const object_pose_interfaces::srv::GetObjectPose_Response & msg)
{
  return object_pose_interfaces::srv::to_yaml(msg);
}

template<>
inline const char * data_type<object_pose_interfaces::srv::GetObjectPose_Response>()
{
  return "object_pose_interfaces::srv::GetObjectPose_Response";
}

template<>
inline const char * name<object_pose_interfaces::srv::GetObjectPose_Response>()
{
  return "object_pose_interfaces/srv/GetObjectPose_Response";
}

template<>
struct has_fixed_size<object_pose_interfaces::srv::GetObjectPose_Response>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<object_pose_interfaces::srv::GetObjectPose_Response>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<object_pose_interfaces::srv::GetObjectPose_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<object_pose_interfaces::srv::GetObjectPose>()
{
  return "object_pose_interfaces::srv::GetObjectPose";
}

template<>
inline const char * name<object_pose_interfaces::srv::GetObjectPose>()
{
  return "object_pose_interfaces/srv/GetObjectPose";
}

template<>
struct has_fixed_size<object_pose_interfaces::srv::GetObjectPose>
  : std::integral_constant<
    bool,
    has_fixed_size<object_pose_interfaces::srv::GetObjectPose_Request>::value &&
    has_fixed_size<object_pose_interfaces::srv::GetObjectPose_Response>::value
  >
{
};

template<>
struct has_bounded_size<object_pose_interfaces::srv::GetObjectPose>
  : std::integral_constant<
    bool,
    has_bounded_size<object_pose_interfaces::srv::GetObjectPose_Request>::value &&
    has_bounded_size<object_pose_interfaces::srv::GetObjectPose_Response>::value
  >
{
};

template<>
struct is_service<object_pose_interfaces::srv::GetObjectPose>
  : std::true_type
{
};

template<>
struct is_service_request<object_pose_interfaces::srv::GetObjectPose_Request>
  : std::true_type
{
};

template<>
struct is_service_response<object_pose_interfaces::srv::GetObjectPose_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__TRAITS_HPP_
