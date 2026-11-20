import express from "express";
import { searchDetailDeviceController } from "../../controllers/device/search_detail_device.controller";
import { searchDevicesController } from "../../controllers/device/search_devices.controller";
const router = express.Router();

router.get('/query_devices', searchDevicesController); // Query params
router.get('/query_devices/device/:shield', searchDetailDeviceController); // Only one param

export default router;