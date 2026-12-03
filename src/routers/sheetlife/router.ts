import express from "express";
import { sheetLifeDeviceController } from "../../controllers/sheetlife/sheet_life_device.controller";
const router = express.Router();

// router.get('/query_devices', searchDevicesController); // Query params
router.post('/sheet_life/device/:shield/:format', sheetLifeDeviceController); // Dos parametros obligatorios

export default router;