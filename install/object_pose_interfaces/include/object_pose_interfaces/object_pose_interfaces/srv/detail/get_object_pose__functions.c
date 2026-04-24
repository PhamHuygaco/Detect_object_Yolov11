// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from object_pose_interfaces:srv/GetObjectPose.idl
// generated code does not contain a copyright notice
#include "object_pose_interfaces/srv/detail/get_object_pose__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"

// Include directives for member types
// Member `camera_type`
// Member `class_label`
// Member `serial_number`
#include "rosidl_runtime_c/string_functions.h"

bool
object_pose_interfaces__srv__GetObjectPose_Request__init(object_pose_interfaces__srv__GetObjectPose_Request * msg)
{
  if (!msg) {
    return false;
  }
  // camera_type
  if (!rosidl_runtime_c__String__init(&msg->camera_type)) {
    object_pose_interfaces__srv__GetObjectPose_Request__fini(msg);
    return false;
  }
  // class_label
  if (!rosidl_runtime_c__String__init(&msg->class_label)) {
    object_pose_interfaces__srv__GetObjectPose_Request__fini(msg);
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__init(&msg->serial_number)) {
    object_pose_interfaces__srv__GetObjectPose_Request__fini(msg);
    return false;
  }
  return true;
}

void
object_pose_interfaces__srv__GetObjectPose_Request__fini(object_pose_interfaces__srv__GetObjectPose_Request * msg)
{
  if (!msg) {
    return;
  }
  // camera_type
  rosidl_runtime_c__String__fini(&msg->camera_type);
  // class_label
  rosidl_runtime_c__String__fini(&msg->class_label);
  // serial_number
  rosidl_runtime_c__String__fini(&msg->serial_number);
}

bool
object_pose_interfaces__srv__GetObjectPose_Request__are_equal(const object_pose_interfaces__srv__GetObjectPose_Request * lhs, const object_pose_interfaces__srv__GetObjectPose_Request * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // camera_type
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->camera_type), &(rhs->camera_type)))
  {
    return false;
  }
  // class_label
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->class_label), &(rhs->class_label)))
  {
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->serial_number), &(rhs->serial_number)))
  {
    return false;
  }
  return true;
}

bool
object_pose_interfaces__srv__GetObjectPose_Request__copy(
  const object_pose_interfaces__srv__GetObjectPose_Request * input,
  object_pose_interfaces__srv__GetObjectPose_Request * output)
{
  if (!input || !output) {
    return false;
  }
  // camera_type
  if (!rosidl_runtime_c__String__copy(
      &(input->camera_type), &(output->camera_type)))
  {
    return false;
  }
  // class_label
  if (!rosidl_runtime_c__String__copy(
      &(input->class_label), &(output->class_label)))
  {
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__copy(
      &(input->serial_number), &(output->serial_number)))
  {
    return false;
  }
  return true;
}

object_pose_interfaces__srv__GetObjectPose_Request *
object_pose_interfaces__srv__GetObjectPose_Request__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Request * msg = (object_pose_interfaces__srv__GetObjectPose_Request *)allocator.allocate(sizeof(object_pose_interfaces__srv__GetObjectPose_Request), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(object_pose_interfaces__srv__GetObjectPose_Request));
  bool success = object_pose_interfaces__srv__GetObjectPose_Request__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
object_pose_interfaces__srv__GetObjectPose_Request__destroy(object_pose_interfaces__srv__GetObjectPose_Request * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    object_pose_interfaces__srv__GetObjectPose_Request__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__init(object_pose_interfaces__srv__GetObjectPose_Request__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Request * data = NULL;

  if (size) {
    data = (object_pose_interfaces__srv__GetObjectPose_Request *)allocator.zero_allocate(size, sizeof(object_pose_interfaces__srv__GetObjectPose_Request), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = object_pose_interfaces__srv__GetObjectPose_Request__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        object_pose_interfaces__srv__GetObjectPose_Request__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__fini(object_pose_interfaces__srv__GetObjectPose_Request__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      object_pose_interfaces__srv__GetObjectPose_Request__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

object_pose_interfaces__srv__GetObjectPose_Request__Sequence *
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Request__Sequence * array = (object_pose_interfaces__srv__GetObjectPose_Request__Sequence *)allocator.allocate(sizeof(object_pose_interfaces__srv__GetObjectPose_Request__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = object_pose_interfaces__srv__GetObjectPose_Request__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__destroy(object_pose_interfaces__srv__GetObjectPose_Request__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    object_pose_interfaces__srv__GetObjectPose_Request__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__are_equal(const object_pose_interfaces__srv__GetObjectPose_Request__Sequence * lhs, const object_pose_interfaces__srv__GetObjectPose_Request__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!object_pose_interfaces__srv__GetObjectPose_Request__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
object_pose_interfaces__srv__GetObjectPose_Request__Sequence__copy(
  const object_pose_interfaces__srv__GetObjectPose_Request__Sequence * input,
  object_pose_interfaces__srv__GetObjectPose_Request__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(object_pose_interfaces__srv__GetObjectPose_Request);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    object_pose_interfaces__srv__GetObjectPose_Request * data =
      (object_pose_interfaces__srv__GetObjectPose_Request *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!object_pose_interfaces__srv__GetObjectPose_Request__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          object_pose_interfaces__srv__GetObjectPose_Request__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!object_pose_interfaces__srv__GetObjectPose_Request__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}


// Include directives for member types
// Member `class_label`
// Member `camera_name`
// Member `serial_number`
// Member `axis`
// Member `error_message`
// already included above
// #include "rosidl_runtime_c/string_functions.h"
// Member `center`
#include "geometry_msgs/msg/detail/point__functions.h"

bool
object_pose_interfaces__srv__GetObjectPose_Response__init(object_pose_interfaces__srv__GetObjectPose_Response * msg)
{
  if (!msg) {
    return false;
  }
  // success
  // class_label
  if (!rosidl_runtime_c__String__init(&msg->class_label)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  // camera_name
  if (!rosidl_runtime_c__String__init(&msg->camera_name)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__init(&msg->serial_number)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  // axis
  if (!rosidl_runtime_c__String__init(&msg->axis)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  // center
  if (!geometry_msgs__msg__Point__init(&msg->center)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  // error_message
  if (!rosidl_runtime_c__String__init(&msg->error_message)) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
    return false;
  }
  return true;
}

void
object_pose_interfaces__srv__GetObjectPose_Response__fini(object_pose_interfaces__srv__GetObjectPose_Response * msg)
{
  if (!msg) {
    return;
  }
  // success
  // class_label
  rosidl_runtime_c__String__fini(&msg->class_label);
  // camera_name
  rosidl_runtime_c__String__fini(&msg->camera_name);
  // serial_number
  rosidl_runtime_c__String__fini(&msg->serial_number);
  // axis
  rosidl_runtime_c__String__fini(&msg->axis);
  // center
  geometry_msgs__msg__Point__fini(&msg->center);
  // error_message
  rosidl_runtime_c__String__fini(&msg->error_message);
}

bool
object_pose_interfaces__srv__GetObjectPose_Response__are_equal(const object_pose_interfaces__srv__GetObjectPose_Response * lhs, const object_pose_interfaces__srv__GetObjectPose_Response * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // success
  if (lhs->success != rhs->success) {
    return false;
  }
  // class_label
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->class_label), &(rhs->class_label)))
  {
    return false;
  }
  // camera_name
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->camera_name), &(rhs->camera_name)))
  {
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->serial_number), &(rhs->serial_number)))
  {
    return false;
  }
  // axis
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->axis), &(rhs->axis)))
  {
    return false;
  }
  // center
  if (!geometry_msgs__msg__Point__are_equal(
      &(lhs->center), &(rhs->center)))
  {
    return false;
  }
  // error_message
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->error_message), &(rhs->error_message)))
  {
    return false;
  }
  return true;
}

bool
object_pose_interfaces__srv__GetObjectPose_Response__copy(
  const object_pose_interfaces__srv__GetObjectPose_Response * input,
  object_pose_interfaces__srv__GetObjectPose_Response * output)
{
  if (!input || !output) {
    return false;
  }
  // success
  output->success = input->success;
  // class_label
  if (!rosidl_runtime_c__String__copy(
      &(input->class_label), &(output->class_label)))
  {
    return false;
  }
  // camera_name
  if (!rosidl_runtime_c__String__copy(
      &(input->camera_name), &(output->camera_name)))
  {
    return false;
  }
  // serial_number
  if (!rosidl_runtime_c__String__copy(
      &(input->serial_number), &(output->serial_number)))
  {
    return false;
  }
  // axis
  if (!rosidl_runtime_c__String__copy(
      &(input->axis), &(output->axis)))
  {
    return false;
  }
  // center
  if (!geometry_msgs__msg__Point__copy(
      &(input->center), &(output->center)))
  {
    return false;
  }
  // error_message
  if (!rosidl_runtime_c__String__copy(
      &(input->error_message), &(output->error_message)))
  {
    return false;
  }
  return true;
}

object_pose_interfaces__srv__GetObjectPose_Response *
object_pose_interfaces__srv__GetObjectPose_Response__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Response * msg = (object_pose_interfaces__srv__GetObjectPose_Response *)allocator.allocate(sizeof(object_pose_interfaces__srv__GetObjectPose_Response), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(object_pose_interfaces__srv__GetObjectPose_Response));
  bool success = object_pose_interfaces__srv__GetObjectPose_Response__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
object_pose_interfaces__srv__GetObjectPose_Response__destroy(object_pose_interfaces__srv__GetObjectPose_Response * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    object_pose_interfaces__srv__GetObjectPose_Response__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__init(object_pose_interfaces__srv__GetObjectPose_Response__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Response * data = NULL;

  if (size) {
    data = (object_pose_interfaces__srv__GetObjectPose_Response *)allocator.zero_allocate(size, sizeof(object_pose_interfaces__srv__GetObjectPose_Response), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = object_pose_interfaces__srv__GetObjectPose_Response__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        object_pose_interfaces__srv__GetObjectPose_Response__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__fini(object_pose_interfaces__srv__GetObjectPose_Response__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      object_pose_interfaces__srv__GetObjectPose_Response__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

object_pose_interfaces__srv__GetObjectPose_Response__Sequence *
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  object_pose_interfaces__srv__GetObjectPose_Response__Sequence * array = (object_pose_interfaces__srv__GetObjectPose_Response__Sequence *)allocator.allocate(sizeof(object_pose_interfaces__srv__GetObjectPose_Response__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = object_pose_interfaces__srv__GetObjectPose_Response__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__destroy(object_pose_interfaces__srv__GetObjectPose_Response__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    object_pose_interfaces__srv__GetObjectPose_Response__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__are_equal(const object_pose_interfaces__srv__GetObjectPose_Response__Sequence * lhs, const object_pose_interfaces__srv__GetObjectPose_Response__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!object_pose_interfaces__srv__GetObjectPose_Response__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
object_pose_interfaces__srv__GetObjectPose_Response__Sequence__copy(
  const object_pose_interfaces__srv__GetObjectPose_Response__Sequence * input,
  object_pose_interfaces__srv__GetObjectPose_Response__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(object_pose_interfaces__srv__GetObjectPose_Response);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    object_pose_interfaces__srv__GetObjectPose_Response * data =
      (object_pose_interfaces__srv__GetObjectPose_Response *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!object_pose_interfaces__srv__GetObjectPose_Response__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          object_pose_interfaces__srv__GetObjectPose_Response__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!object_pose_interfaces__srv__GetObjectPose_Response__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
