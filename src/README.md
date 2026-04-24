# object_pose_service_pose_only_package_3cams_v8

3-camera ROS2 package for pose-only center output.

Supported labels:
- medical-box (exact only) -> MEDICAL_BOX algorithm
- medical-box-small (exact only) -> MEDICAL_BOX_SMALL scenario, same medical-box estimator flow
- block -> family match block/block1/block2
- block1 (exact only)
- block2 (exact only)
- saline_bottle (exact only)

Algorithms by camera and object:
- TOP + MEDICAL_BOX / SMALL -> top_medbox_rect_corners
- INHAND + MEDICAL_BOX / SMALL -> inhand_medbox_ransac_corners
- TOP + BLOCK -> top_block_moments
- INHAND + BLOCK -> inhand_block_moments_cloud
- TOP + BOTTLE -> top_bottle_ellipse_edge
- INHAND + BOTTLE -> inhand_bottle_edge_depth

Output service fields:
- class_label
- camera_name
- serial_number
- axis = X right, Y down, Z forward
- center.x/y/z
- error_message
