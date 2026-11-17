import ExcelJS from 'exceljs';
import path from "path";
import { Device } from "../../classes/device";

export async function bookDevice(device:Device) {
    try {
        console.log(device)

        const book = new ExcelJS.Workbook();
        book.creator = 'Luis A';
        book.lastModifiedBy = 'Luis A';
        book.created = new Date(1985, 8, 30);
        book.modified = new Date();
        book.lastPrinted = new Date(2016, 9, 27);

        const sheetlife_general = book.addWorksheet(`F-INF-002 ${device.shield}`);
        const sheetlife_maintenance = book.addWorksheet(`F-INF-002-2 ${device.shield}`);

        await book.xlsx.writeFile(path.resolve('.reports', 'prueba.xlsx'));

        
    } catch (error) {
        return error
    }
}