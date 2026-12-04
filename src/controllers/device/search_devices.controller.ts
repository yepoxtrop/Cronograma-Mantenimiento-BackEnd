import { DeviceFilters } from '../../classes/device_filter';
import { searchDevices } from '../../modules/activos/search_devices';
import { type Request, type Response, type NextFunction } from 'express';

/**
 * Atiende la solicitud para buscar dispositivos según los filtros recibidos
 * como parámetros de consulta.
 *
 * Convierte a mayúsculas los valores de `serial`, `model`, `brand` y
 * `location`; `shield` se envía sin cambios al módulo de búsqueda.
 *
 * @param req Solicitud HTTP con los filtros de búsqueda en `req.query`.
 * @param res Respuesta HTTP con los dispositivos encontrados o un mensaje de error.
 * @returns Una respuesta JSON con estado 200 si la consulta tiene resultados,
 * 404 si no devuelve datos o 500 si ocurre un error.
 */
export const searchDevicesController = async (req:Request, res:Response) =>{
    const { serial, shield, model, brand, location } = req.query;
    const filters:DeviceFilters = {
        serial: serial.toUpperCase(),
        shield: shield,
        model: model.toUpperCase(),
        brand: brand.toUpperCase(),
        location: location.toUpperCase()
    }

    try {
        const query = await searchDevices(filters);

        if (!query) {
            res.status(404).json({ message: "No se encontraron dispositivos." });
            return;
        }

        if (query instanceof Error) {
            res.status(500).json({
                "message":"Error en la consulta"
            });
            throw query;
        }

        res.status(200).json(query);
    } catch (error) {
        res.status(500).json({
            "message":"Error interno del sistema"
        })
    }
    
}