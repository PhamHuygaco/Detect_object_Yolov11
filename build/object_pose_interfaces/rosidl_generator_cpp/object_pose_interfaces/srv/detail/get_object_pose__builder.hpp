// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from object_pose_interfaces:srv/GetObjectPose.idl
// generated code does not contain a copyright notice

#ifndef OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__BUILDER_HPP_
#define OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "object_pose_interfaces/srv/detail/get_object_pose__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace object_pose_interfaces
{

namespace srv
{

namespace builder
{

class Init_GetObjectPose_Request_serial_number
{
public:
  explicit Init_GetObjectPose_Request_serial_number(::object_pose_interfaces::srv::GetObjectPose_Request & msg)
  : msg_(msg)
  {}
  ::object_pose_interfaces::srv::GetObjectPose_Request serial_number(::object_pose_interfaces::srv::GetObjectPose_Request::_serial_number_type arg)
  {
    msg_.serial_number = std::move(arg);
    return std::move(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Request msg_;
};

class Init_GetObjectPose_Request_class_label
{
public:
  explicit Init_GetObjectPose_Request_class_label(::object_pose_interfaces::srv::GetObjectPose_Request & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Request_serial_number class_label(::object_pose_interfaces::srv::GetObjectPose_Request::_class_label_type arg)
  {
    msg_.class_label = std::move(arg);
    return Init_GetObjectPose_Request_serial_number(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Request msg_;
};

class Init_GetObjectPose_Request_camera_type
{
public:
  Init_GetObjectPose_Request_camera_type()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GetObjectPose_Request_class_label camera_type(::object_pose_interfaces::srv::GetObjectPose_Request::_camera_type_type arg)
  {
    msg_.camera_type = std::move(arg);
    return Init_GetObjectPose_Request_class_label(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Request msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::object_pose_interfaces::srv::GetObjectPose_Request>()
{
  return object_pose_interfaces::srv::builder::Init_GetObjectPose_Request_camera_type();
}

}  // namespace object_pose_interfaces


namespace object_pose_interfaces
{

namespace srv
{

namespace builder
{

class Init_GetObjectPose_Response_error_message
{
public:
  explicit Init_GetObjectPose_Response_error_message(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  ::object_pose_interfaces::srv::GetObjectPose_Response error_message(::object_pose_interfaces::srv::GetObjectPose_Response::_error_message_type arg)
  {
    msg_.error_message = std::move(arg);
    return std::move(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_center
{
public:
  explicit Init_GetObjectPose_Response_center(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Response_error_message center(::object_pose_interfaces::srv::GetObjectPose_Response::_center_type arg)
  {
    msg_.center = std::move(arg);
    return Init_GetObjectPose_Response_error_message(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_axis
{
public:
  explicit Init_GetObjectPose_Response_axis(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Response_center axis(::object_pose_interfaces::srv::GetObjectPose_Response::_axis_type arg)
  {
    msg_.axis = std::move(arg);
    return Init_GetObjectPose_Response_center(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_serial_number
{
public:
  explicit Init_GetObjectPose_Response_serial_number(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Response_axis serial_number(::object_pose_interfaces::srv::GetObjectPose_Response::_serial_number_type arg)
  {
    msg_.serial_number = std::move(arg);
    return Init_GetObjectPose_Response_axis(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_camera_name
{
public:
  explicit Init_GetObjectPose_Response_camera_name(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Response_serial_number camera_name(::object_pose_interfaces::srv::GetObjectPose_Response::_camera_name_type arg)
  {
    msg_.camera_name = std::move(arg);
    return Init_GetObjectPose_Response_serial_number(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_class_label
{
public:
  explicit Init_GetObjectPose_Response_class_label(::object_pose_interfaces::srv::GetObjectPose_Response & msg)
  : msg_(msg)
  {}
  Init_GetObjectPose_Response_camera_name class_label(::object_pose_interfaces::srv::GetObjectPose_Response::_class_label_type arg)
  {
    msg_.class_label = std::move(arg);
    return Init_GetObjectPose_Response_camera_name(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

class Init_GetObjectPose_Response_success
{
public:
  Init_GetObjectPose_Response_success()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_GetObjectPose_Response_class_label success(::object_pose_interfaces::srv::GetObjectPose_Response::_success_type arg)
  {
    msg_.success = std::move(arg);
    return Init_GetObjectPose_Response_class_label(msg_);
  }

private:
  ::object_pose_interfaces::srv::GetObjectPose_Response msg_;
};

}  // namespace builder

}  // namespace srv

template<typename MessageType>
auto build();

template<>
inline
auto build<::object_pose_interfaces::srv::GetObjectPose_Response>()
{
  return object_pose_interfaces::srv::builder::Init_GetObjectPose_Response_success();
}

}  // namespace object_pose_interfaces

#endif  // OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__BUILDER_HPP_
