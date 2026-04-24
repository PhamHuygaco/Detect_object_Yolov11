#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};




// Corresponds to object_pose_interfaces__srv__GetObjectPose_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetObjectPose_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub camera_type: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub class_label: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub serial_number: std::string::String,

}



impl Default for GetObjectPose_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetObjectPose_Request::default())
  }
}

impl rosidl_runtime_rs::Message for GetObjectPose_Request {
  type RmwMsg = super::srv::rmw::GetObjectPose_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        camera_type: msg.camera_type.as_str().into(),
        class_label: msg.class_label.as_str().into(),
        serial_number: msg.serial_number.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        camera_type: msg.camera_type.as_str().into(),
        class_label: msg.class_label.as_str().into(),
        serial_number: msg.serial_number.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      camera_type: msg.camera_type.to_string(),
      class_label: msg.class_label.to_string(),
      serial_number: msg.serial_number.to_string(),
    }
  }
}


// Corresponds to object_pose_interfaces__srv__GetObjectPose_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct GetObjectPose_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub class_label: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub camera_name: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub serial_number: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub axis: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub center: geometry_msgs::msg::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub error_message: std::string::String,

}



impl Default for GetObjectPose_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::srv::rmw::GetObjectPose_Response::default())
  }
}

impl rosidl_runtime_rs::Message for GetObjectPose_Response {
  type RmwMsg = super::srv::rmw::GetObjectPose_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        class_label: msg.class_label.as_str().into(),
        camera_name: msg.camera_name.as_str().into(),
        serial_number: msg.serial_number.as_str().into(),
        axis: msg.axis.as_str().into(),
        center: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.center)).into_owned(),
        error_message: msg.error_message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        class_label: msg.class_label.as_str().into(),
        camera_name: msg.camera_name.as_str().into(),
        serial_number: msg.serial_number.as_str().into(),
        axis: msg.axis.as_str().into(),
        center: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.center)).into_owned(),
        error_message: msg.error_message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      class_label: msg.class_label.to_string(),
      camera_name: msg.camera_name.to_string(),
      serial_number: msg.serial_number.to_string(),
      axis: msg.axis.to_string(),
      center: geometry_msgs::msg::Point::from_rmw_message(msg.center),
      error_message: msg.error_message.to_string(),
    }
  }
}






#[link(name = "object_pose_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__object_pose_interfaces__srv__GetObjectPose() -> *const std::ffi::c_void;
}

// Corresponds to object_pose_interfaces__srv__GetObjectPose
#[allow(missing_docs, non_camel_case_types)]
pub struct GetObjectPose;

impl rosidl_runtime_rs::Service for GetObjectPose {
    type Request = GetObjectPose_Request;
    type Response = GetObjectPose_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__object_pose_interfaces__srv__GetObjectPose() }
    }
}


