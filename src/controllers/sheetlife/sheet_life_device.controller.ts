import { type Response } from 'express';
import path from 'path';
import { Device } from '../../classes/device';
import { searchDetailDevice } from '../../modules/activos/search_detail_device';
import { bookDevice } from '../../modules/sheetlife/sheetlife_device';

export const sheetLifeDeviceController = async (req: { params: { shield: string; format: string } }, res: Response) => {
    const { shield, format } = req.params;

    if (!shield.trim() || !format.trim()) {
        return res.status(400).json({ message: 'Parametros erroneos' });
    }

    if (format.toLowerCase() !== 'xlsx') {
        return res.status(400).json({ message: 'Opcion de formato erronea' });
    }

    try {
        const query = await searchDetailDevice(shield);
        if (query instanceof Error) {
            throw query;
        }

        if (query === null) {
            return res.status(404).json({ message: 'No se encontró el dispositivo.' });
        }
        if (!(query instanceof Device)) {
            throw new Error('La consulta no devolvió un dispositivo válido.');
        }

        const filePath = await bookDevice(query);
        res.download(filePath, path.basename(filePath), { dotfiles: 'allow' }, (error?: Error) => {
            if (error) {
                console.error('Error al enviar el archivo:', error);
                if (!res.headersSent) {
                    res.status(500).json({ message: 'Error al enviar el archivo' });
                }
            }
        })
    }catch(e){
        console.error(e);
        res.status(500).json({ message: 'Error interno del sistema' });
    }
};