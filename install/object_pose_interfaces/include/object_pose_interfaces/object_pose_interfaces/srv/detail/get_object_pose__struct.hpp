// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from object_pose_interfaces:srv/GetObjectPose.idl
// generated code does not contain a copyright notice

#ifndef OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_HPP_
#define OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Request __attribute__((deprecated))
#else
# define DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Request __declspec(deprecated)
#endif

namespace object_pose_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetObjectPose_Request_
{
  using Type = GetObjectPose_Request_<ContainerAllocator>;

  explicit GetObjectPose_Request_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->camera_type = "";
      this->class_label = "";
      this->serial_number = "";
    }
  }

  explicit GetObjectPose_Request_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : camera_type(_alloc),
    class_label(_alloc),
    serial_number(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->camera_type = "";
      this->class_label = "";
      this->serial_number = "";
    }
  }

  // field types and members
  using _camera_type_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _camera_type_type camera_type;
  using _class_label_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _class_label_type class_label;
  using _serial_number_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _serial_number_type serial_number;

  // setters for named parameter idiom
  Type & set__camera_type(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->camera_type = _arg;
    return *this;
  }
  Type & set__class_label(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->class_label = _arg;
    return *this;
  }
  Type & set__serial_number(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->serial_number = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> *;
  using ConstRawPtr =
    const object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Request
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Request
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Request_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetObjectPose_Request_ & other) const
  {
    if (this->camera_type != other.camera_type) {
      return false;
    }
    if (this->class_label != other.class_label) {
      return false;
    }
    if (this->serial_number != other.serial_number) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetObjectPose_Request_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetObjectPose_Request_

// alias to use template instance with default allocator
using GetObjectPose_Request =
  object_pose_interfaces::srv::GetObjectPose_Request_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace object_pose_interfaces


// Include directives for member types
// Member 'center'
#include "geometry_msgs/msg/detail/point__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Response __attribute__((deprecated))
#else
# define DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Response __declspec(deprecated)
#endif

namespace object_pose_interfaces
{

namespace srv
{

// message struct
template<class ContainerAllocator>
struct GetObjectPose_Response_
{
  using Type = GetObjectPose_Response_<ContainerAllocator>;

  explicit GetObjectPose_Response_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : center(_init)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->class_label = "";
      this->camera_name = "";
      this->serial_number = "";
      this->axis = "";
      this->error_message = "";
    }
  }

  explicit GetObjectPose_Response_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : class_label(_alloc),
    camera_name(_alloc),
    serial_number(_alloc),
    axis(_alloc),
    center(_alloc, _init),
    error_message(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->success = false;
      this->class_label = "";
      this->camera_name = "";
      this->serial_number = "";
      this->axis = "";
      this->error_message = "";
    }
  }

  // field types and members
  using _success_type =
    bool;
  _success_type success;
  using _class_label_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _class_label_type class_label;
  using _camera_name_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _camera_name_type camera_name;
  using _serial_number_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _serial_number_type serial_number;
  using _axis_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _axis_type axis;
  using _center_type =
    geometry_msgs::msg::Point_<ContainerAllocator>;
  _center_type center;
  using _error_message_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _error_message_type error_message;

  // setters for named parameter idiom
  Type & set__success(
    const bool & _arg)
  {
    this->success = _arg;
    return *this;
  }
  Type & set__class_label(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->class_label = _arg;
    return *this;
  }
  Type & set__camera_name(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->camera_name = _arg;
    return *this;
  }
  Type & set__serial_number(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->serial_number = _arg;
    return *this;
  }
  Type & set__axis(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->axis = _arg;
    return *this;
  }
  Type & set__center(
    const geometry_msgs::msg::Point_<ContainerAllocator> & _arg)
  {
    this->center = _arg;
    return *this;
  }
  Type & set__error_message(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->error_message = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> *;
  using ConstRawPtr =
    const object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Response
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__object_pose_interfaces__srv__GetObjectPose_Response
    std::shared_ptr<object_pose_interfaces::srv::GetObjectPose_Response_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const GetObjectPose_Response_ & other) const
  {
    if (this->success != other.success) {
      return false;
    }
    if (this->class_label != other.class_label) {
      return false;
    }
    if (this->camera_name != other.camera_name) {
      return false;
    }
    if (this->serial_number != other.serial_number) {
      return false;
    }
    if (this->axis != other.axis) {
      return false;
    }
    if (this->center != other.center) {
      return false;
    }
    if (this->error_message != other.error_message) {
      return false;
    }
    return true;
  }
  bool operator!=(const GetObjectPose_Response_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct GetObjectPose_Response_

// alias to use template instance with default allocator
using GetObjectPose_Response =
  object_pose_interfaces::srv::GetObjectPose_Response_<std::allocator<void>>;

// constant definitions

}  // namespace srv

}  // namespace object_pose_interfaces

namespace object_pose_interfaces
{

namespace srv
{

struct GetObjectPose
{
  using Request = object_pose_interfaces::srv::GetObjectPose_Request;
  using Response = object_pose_interfaces::srv::GetObjectPose_Response;
};

}  // namespace srv

}  // namespace object_pose_interfaces

#endif  // OBJECT_POSE_INTERFACES__SRV__DETAIL__GET_OBJECT_POSE__STRUCT_HPP_
