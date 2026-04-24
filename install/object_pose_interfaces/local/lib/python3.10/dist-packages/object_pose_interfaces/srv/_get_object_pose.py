# generated from rosidl_generator_py/resource/_idl.py.em
# with input from object_pose_interfaces:srv/GetObjectPose.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_GetObjectPose_Request(type):
    """Metaclass of message 'GetObjectPose_Request'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('object_pose_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'object_pose_interfaces.srv.GetObjectPose_Request')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__get_object_pose__request
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__get_object_pose__request
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__get_object_pose__request
            cls._TYPE_SUPPORT = module.type_support_msg__srv__get_object_pose__request
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__get_object_pose__request

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class GetObjectPose_Request(metaclass=Metaclass_GetObjectPose_Request):
    """Message class 'GetObjectPose_Request'."""

    __slots__ = [
        '_camera_type',
        '_class_label',
        '_serial_number',
    ]

    _fields_and_field_types = {
        'camera_type': 'string',
        'class_label': 'string',
        'serial_number': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.camera_type = kwargs.get('camera_type', str())
        self.class_label = kwargs.get('class_label', str())
        self.serial_number = kwargs.get('serial_number', str())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.camera_type != other.camera_type:
            return False
        if self.class_label != other.class_label:
            return False
        if self.serial_number != other.serial_number:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def camera_type(self):
        """Message field 'camera_type'."""
        return self._camera_type

    @camera_type.setter
    def camera_type(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'camera_type' field must be of type 'str'"
        self._camera_type = value

    @builtins.property
    def class_label(self):
        """Message field 'class_label'."""
        return self._class_label

    @class_label.setter
    def class_label(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'class_label' field must be of type 'str'"
        self._class_label = value

    @builtins.property
    def serial_number(self):
        """Message field 'serial_number'."""
        return self._serial_number

    @serial_number.setter
    def serial_number(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'serial_number' field must be of type 'str'"
        self._serial_number = value


# Import statements for member types

# already imported above
# import builtins

# already imported above
# import rosidl_parser.definition


class Metaclass_GetObjectPose_Response(type):
    """Metaclass of message 'GetObjectPose_Response'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('object_pose_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'object_pose_interfaces.srv.GetObjectPose_Response')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__srv__get_object_pose__response
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__srv__get_object_pose__response
            cls._CONVERT_TO_PY = module.convert_to_py_msg__srv__get_object_pose__response
            cls._TYPE_SUPPORT = module.type_support_msg__srv__get_object_pose__response
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__srv__get_object_pose__response

            from geometry_msgs.msg import Point
            if Point.__class__._TYPE_SUPPORT is None:
                Point.__class__.__import_type_support__()

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class GetObjectPose_Response(metaclass=Metaclass_GetObjectPose_Response):
    """Message class 'GetObjectPose_Response'."""

    __slots__ = [
        '_success',
        '_class_label',
        '_camera_name',
        '_serial_number',
        '_axis',
        '_center',
        '_error_message',
    ]

    _fields_and_field_types = {
        'success': 'boolean',
        'class_label': 'string',
        'camera_name': 'string',
        'serial_number': 'string',
        'axis': 'string',
        'center': 'geometry_msgs/Point',
        'error_message': 'string',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.UnboundedString(),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.success = kwargs.get('success', bool())
        self.class_label = kwargs.get('class_label', str())
        self.camera_name = kwargs.get('camera_name', str())
        self.serial_number = kwargs.get('serial_number', str())
        self.axis = kwargs.get('axis', str())
        from geometry_msgs.msg import Point
        self.center = kwargs.get('center', Point())
        self.error_message = kwargs.get('error_message', str())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.success != other.success:
            return False
        if self.class_label != other.class_label:
            return False
        if self.camera_name != other.camera_name:
            return False
        if self.serial_number != other.serial_number:
            return False
        if self.axis != other.axis:
            return False
        if self.center != other.center:
            return False
        if self.error_message != other.error_message:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def success(self):
        """Message field 'success'."""
        return self._success

    @success.setter
    def success(self, value):
        if __debug__:
            assert \
                isinstance(value, bool), \
                "The 'success' field must be of type 'bool'"
        self._success = value

    @builtins.property
    def class_label(self):
        """Message field 'class_label'."""
        return self._class_label

    @class_label.setter
    def class_label(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'class_label' field must be of type 'str'"
        self._class_label = value

    @builtins.property
    def camera_name(self):
        """Message field 'camera_name'."""
        return self._camera_name

    @camera_name.setter
    def camera_name(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'camera_name' field must be of type 'str'"
        self._camera_name = value

    @builtins.property
    def serial_number(self):
        """Message field 'serial_number'."""
        return self._serial_number

    @serial_number.setter
    def serial_number(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'serial_number' field must be of type 'str'"
        self._serial_number = value

    @builtins.property
    def axis(self):
        """Message field 'axis'."""
        return self._axis

    @axis.setter
    def axis(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'axis' field must be of type 'str'"
        self._axis = value

    @builtins.property
    def center(self):
        """Message field 'center'."""
        return self._center

    @center.setter
    def center(self, value):
        if __debug__:
            from geometry_msgs.msg import Point
            assert \
                isinstance(value, Point), \
                "The 'center' field must be a sub message of type 'Point'"
        self._center = value

    @builtins.property
    def error_message(self):
        """Message field 'error_message'."""
        return self._error_message

    @error_message.setter
    def error_message(self, value):
        if __debug__:
            assert \
                isinstance(value, str), \
                "The 'error_message' field must be of type 'str'"
        self._error_message = value


class Metaclass_GetObjectPose(type):
    """Metaclass of service 'GetObjectPose'."""

    _TYPE_SUPPORT = None

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('object_pose_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'object_pose_interfaces.srv.GetObjectPose')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._TYPE_SUPPORT = module.type_support_srv__srv__get_object_pose

            from object_pose_interfaces.srv import _get_object_pose
            if _get_object_pose.Metaclass_GetObjectPose_Request._TYPE_SUPPORT is None:
                _get_object_pose.Metaclass_GetObjectPose_Request.__import_type_support__()
            if _get_object_pose.Metaclass_GetObjectPose_Response._TYPE_SUPPORT is None:
                _get_object_pose.Metaclass_GetObjectPose_Response.__import_type_support__()


class GetObjectPose(metaclass=Metaclass_GetObjectPose):
    from object_pose_interfaces.srv._get_object_pose import GetObjectPose_Request as Request
    from object_pose_interfaces.srv._get_object_pose import GetObjectPose_Response as Response

    def __init__(self):
        raise NotImplementedError('Service classes can not be instantiated')
