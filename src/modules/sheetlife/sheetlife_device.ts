import ExcelJS from 'exceljs';
import path from "path";
import { Device } from "../../classes/device";

export async function bookDevice(device:Device) {
    try {

        // Crear Libro
        const book = new ExcelJS.Workbook();
        book.creator = 'Luis A';
        book.lastModifiedBy = 'Luis A';
        book.created = new Date(1985, 8, 30);
        book.modified = new Date();
        book.lastPrinted = new Date(2016, 9, 27);

        //Primera Hoja
        const sheetlife_general = book.addWorksheet(`F-INF-002 ${device.shield}`);

        //Construir maqueta
        sheetlife_general.mergeCells('A1:B3');
        sheetlife_general.mergeCells('C1:I3');
        sheetlife_general.mergeCells('A4:K4');
        sheetlife_general.mergeCells('A5:K5');
        sheetlife_general.mergeCells('A6:B6');
        sheetlife_general.mergeCells('C6:E6');
        sheetlife_general.mergeCells('F6:K6');
        sheetlife_general.mergeCells('A7:K7');
        sheetlife_general.mergeCells('A8:K8');
        sheetlife_general.mergeCells('A9:K9');
        sheetlife_general.mergeCells('A10:K10');
        sheetlife_general.mergeCells('B11:C11');
        sheetlife_general.mergeCells('D11:E11');
        sheetlife_general.mergeCells('F11:G11');
        sheetlife_general.mergeCells('H11:I11');
        sheetlife_general.mergeCells('J11:K11');
        sheetlife_general.mergeCells('B12:C12');
        sheetlife_general.mergeCells('D12:E12');
        sheetlife_general.mergeCells('F12:G12');
        sheetlife_general.mergeCells('H12:I12');
        sheetlife_general.mergeCells('J12:K12');
        sheetlife_general.mergeCells('B13:C13');
        sheetlife_general.mergeCells('D13:E13');
        sheetlife_general.mergeCells('F13:G13');
        sheetlife_general.mergeCells('H13:I13');
        sheetlife_general.mergeCells('J13:K13');
        sheetlife_general.mergeCells('B14:C14');
        sheetlife_general.mergeCells('D14:E14');
        sheetlife_general.mergeCells('F14:G14');
        sheetlife_general.mergeCells('H14:I14');
        sheetlife_general.mergeCells('J14:K14');
        sheetlife_general.mergeCells('B15:C15');
        sheetlife_general.mergeCells('D15:E15');
        sheetlife_general.mergeCells('F15:G15');
        sheetlife_general.mergeCells('H15:I15');
        sheetlife_general.mergeCells('J15:K15');
        sheetlife_general.mergeCells('B16:C16');
        sheetlife_general.mergeCells('D16:E16');
        sheetlife_general.mergeCells('F16:G16');
        sheetlife_general.mergeCells('H16:I16');
        sheetlife_general.mergeCells('J16:K16');
        sheetlife_general.mergeCells('B17:C17');
        sheetlife_general.mergeCells('D17:E17');
        sheetlife_general.mergeCells('F17:G17');
        sheetlife_general.mergeCells('H17:I17');
        sheetlife_general.mergeCells('J17:K17');
        sheetlife_general.mergeCells('B18:C18');
        sheetlife_general.mergeCells('D18:E18');
        sheetlife_general.mergeCells('F18:G18');
        sheetlife_general.mergeCells('H18:I18');
        sheetlife_general.mergeCells('J18:K18');
        sheetlife_general.mergeCells('A19:K19');
        sheetlife_general.mergeCells('A20:K20');
        sheetlife_general.mergeCells('A21:K21');
        sheetlife_general.mergeCells('B22:F22');
        sheetlife_general.mergeCells('G22:H22');
        sheetlife_general.mergeCells('I22:K22');
        sheetlife_general.mergeCells('B23:F23');
        sheetlife_general.mergeCells('G23:H23');
        sheetlife_general.mergeCells('I23:K23');
        sheetlife_general.mergeCells('B24:F24');
        sheetlife_general.mergeCells('G24:H24');
        sheetlife_general.mergeCells('I24:K24');
        sheetlife_general.mergeCells('B25:F25');
        sheetlife_general.mergeCells('G25:H25');
        sheetlife_general.mergeCells('I25:K25');
        sheetlife_general.mergeCells('B26:F26');
        sheetlife_general.mergeCells('G26:H26');
        sheetlife_general.mergeCells('I26:K26');
        sheetlife_general.mergeCells('A27:K27');
        sheetlife_general.mergeCells('B28:F28');
        sheetlife_general.mergeCells('G28:H28');
        sheetlife_general.mergeCells('I28:K28');
        sheetlife_general.mergeCells('B29:F29');
        sheetlife_general.mergeCells('G29:H29');
        sheetlife_general.mergeCells('I29:K29');
        sheetlife_general.mergeCells('B30:F30');
        sheetlife_general.mergeCells('G30:H30');
        sheetlife_general.mergeCells('I30:K30');
        sheetlife_general.mergeCells('B31:K31');
        sheetlife_general.mergeCells('A32:K32');
        sheetlife_general.mergeCells('B33:K33');
        sheetlife_general.mergeCells('B34:K34');
        sheetlife_general.mergeCells('B35:K35');
        sheetlife_general.mergeCells('B36:K36');
        sheetlife_general.mergeCells('A37:K37');
        sheetlife_general.mergeCells('B38:G38');
        sheetlife_general.mergeCells('H38:I38');
        sheetlife_general.mergeCells('J38:K38');
        sheetlife_general.mergeCells('B39:C39');
        sheetlife_general.mergeCells('D39:E39');
        sheetlife_general.mergeCells('F39:G39');
        sheetlife_general.mergeCells('H39:I39');
        sheetlife_general.mergeCells('J39:K39');
        sheetlife_general.mergeCells('B40:F40');
        sheetlife_general.mergeCells('G40:H40');
        sheetlife_general.mergeCells('I40:K40');
        sheetlife_general.mergeCells('A41:K41');
        sheetlife_general.mergeCells('A42:F42');
        sheetlife_general.mergeCells('G42:K42');
        sheetlife_general.mergeCells('B43:F43');
        sheetlife_general.mergeCells('G43:H43');
        sheetlife_general.mergeCells('I43:K43');
        sheetlife_general.mergeCells('B44:F44');
        sheetlife_general.mergeCells('G44:H44');
        sheetlife_general.mergeCells('I44:K44');
        sheetlife_general.mergeCells('B45:F45');
        sheetlife_general.mergeCells('G45:H45');
        sheetlife_general.mergeCells('I45:K45');
        
        // Logo empresarial
        const imageId1 = book.addImage({
            filename: './src/media/logo.png',
            extension: 'png',
        });
        sheetlife_general.addImage(imageId1, {
            tl: { col: 0.35, row: 0 },
            ext: { width: 80, height: 59 }
        });

        // Configuracion celdas
        const setCell = (
            address: string ,
            value: string | number | Date | [string, string],
            horizontal: "left" | "center" = "left"
        ) => {
            const cell = sheetlife_general.getCell(address);
            if (Array.isArray(value)){
                const [text, sheetName] = value;
                if (text === undefined || sheetName === undefined) {
                    throw new Error(`Invalid hyperlink data for cell ${address}`);
                }
                const targetSheet = sheetName.replace(/'/g, "''");
                const displayText = text.replace(/"/g, '""');
                cell.value = {
                    formula: `HYPERLINK("#'${targetSheet}'!A1","${displayText}")`,
                    result: text
                }
            }else{
                cell.value = value;
            };
            
            cell.font = { name: "Arial", size: 8 };
            cell.alignment = {
                vertical: "middle",
                horizontal,
                wrapText: true
            };
            if (value instanceof Date) {
                cell.numFmt = "dd/mm/yyyy";
            }
        };
    
        setCell('C1', 'HOJA DE VIDA EQUIPO DE COMPUTO', 'center');
        sheetlife_general.getCell('C1').font = {
            name: 'Arial',
            bold:true, 
            size:14
        };
        setCell('J1', 'CÓDIGO', 'left');
        setCell('K1', 'F-INF-002', 'left');
        setCell('J2', 'VERSIÓN', 'left');
        setCell('K2', 2, 'left');
        setCell('J3', 'FECHA', 'left');
        setCell('K3', '21/04/2023', 'left');
        setCell('A5', '1. DATOS DEL USUARIO.', 'center');
        sheetlife_general.getCell('A5').font = {
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A5').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A9', '2. DATOS DEL EQUIPO.', 'center');
        sheetlife_general.getCell('A9').font = { 
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A9').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A10', '2.1 CONFIGURACIÓN ACTUAL HARDWARE.', 'center');
        sheetlife_general.getCell('A10').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFD9E2F3' }
        };
        sheetlife_general.getCell('A10').alignment = { 
            vertical: 'middle', 
            horizontal: 'center', 
            wrapText: true 
        };
        setCell('A19', '2.2 Fecha límite de vida útil.', 'center');
        sheetlife_general.getCell('A19').alignment = { 
            vertical: 'middle', 
            horizontal: 'center', 
            wrapText: true 
        };
        sheetlife_general.getCell('A19').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFD9E2F3' }
        };
        setCell('A21', '2.3 SOFTWARE.', 'center');
        sheetlife_general.getCell('A21').font = { 
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A21').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A27', 'Plugins', 'center');
        sheetlife_general.getCell('A27').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFD9E2F3' }
        };
        setCell('A32', '3. ESPECIFICACIONES DE FUNCIONAMIENTO DEL FABRICANTE', 'center');
        sheetlife_general.getCell('A32').font = { 
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A32').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A37', '4. DATOS DEL PROVEEDOR.', 'center');
        sheetlife_general.getCell('A37').font = { 
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A37').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A41', '5. RESPONSABLE INFORMACIÓN.', 'center');
        sheetlife_general.getCell('A41').font = { 
            name: 'Arial',
            size:10,
            bold: true
        };
        sheetlife_general.getCell('A41').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFB4C7E7' }
        };
        setCell('A42', 'Diligenciado Por.', 'center');
        sheetlife_general.getCell('A42').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFD9E2F3' }
        };
        setCell('G42', 'Aprobado Por.', 'center');
        sheetlife_general.getCell('G42').fill = {
            type: 'pattern',
            pattern: 'solid',
            fgColor: { argb: 'FFD9E2F3' }
        };
        setCell("A6", "Fecha Elaboración:");
        setCell("C6", new Date(), "center");
        setCell("F6", "Dependencia: SISTEMAS");
        setCell("A7", `Nombre y Cargo Responsable del Equipo: ${device.mangerSystem ?? "N/D"}`, "center");
        setCell("A8", `Sede ${device.location ?? "N/D"}`, "center");
        setCell("A11", "Marca PC:");
        setCell("B11", device.brand);
        setCell("D11", "Marca Teclado:");
        setCell("F11", "N/A");
        setCell("H11", "Marca Monitor 1:");
        setCell("J11", "N/A");
        setCell("A12", "Modelo PC:");
        setCell("B12", device.deviceModel);
        setCell("D12", "Serial Teclado:");
        setCell("F12", "N/A");
        setCell("H12", "Modelo Monitor 1:");
        setCell("J12", "N/A");
        setCell("A13", "Serial PC:");
        setCell("B13", [device.serial, `F-INF-002-2 ${device.shield}`]);
        const serialCell = sheetlife_general.getCell('B13');
        serialCell.font = {
            ...serialCell.font,
            color: { argb: 'FF0000FF' },
            underline: true,
        };
        setCell("D13", "Marca Mouse:");
        setCell("F13", "N/A");
        setCell("H13", "Serial Monitor 1:");
        setCell("J13", "N/A");
        setCell("A14", "Placa Inventario:");
        setCell("B14", device.shield);
        setCell("D14", "Serial Mouse:");
        setCell("F14", "N/A");
        setCell("H14", "Marca Monitor 2:");
        setCell("J14", "N/A");
        setCell("A15", "Procesador:");
        setCell("B15", "N/D");
        setCell("D15", "Velocidad MHz:");
        setCell("F15", "N/D");
        setCell("H15", "Modelo Monitor 2:");
        setCell("J15", "N/A");
        setCell("A16", "Memoria RAM:");
        setCell("B16", "N/D");
        setCell("D16", "Velocidad Mb:");
        setCell("F16", "N/D");
        setCell("H16", "Serial Monitor 2:");
        setCell("J16", "N/A");
        setCell("A17", "Disco Duro:");
        setCell("B17", "N/D");
        setCell("D17", "Capacidad GB:");
        setCell("F17", "N/D");
        setCell("A18", "Tarjeta Video:");
        setCell("B18", "N/D");
        setCell("D18", "Velocidad VGA:");
        setCell("F18", "N/D");
        setCell("A20", device.usefulLife ?? "N/D", "center");
        setCell("A22", "Sistema Operativo:");
        setCell("B22", "N/D");
        setCell("G22", "Internet Explorer:");
        setCell("I22", "N/D");
        setCell("A23", "Paquete Office:");
        setCell("B23", "N/D");
        setCell("G23", "Mozilla Firefox:");
        setCell("I23", "N/D");
        setCell("A24", "Antivirus:");
        setCell("B24", "N/D");
        setCell("G24", "Google Chrome:");
        setCell("I24", "N/D");
        setCell("A25", "Winrar:");
        setCell("B25", "N/D");
        setCell("G25", "Nitro PDF:");
        setCell("I25", "N/D");
        setCell("A26", "Otros:");
        setCell("B26", "N/D");
        setCell("A28", "Acrobat Reader:");
        setCell("B28", "N/D");
        setCell("G28", "VNC:");
        setCell("I28", "N/D");
        setCell("A29", "Java:");
        setCell("B29", "N/D");
        setCell("G29", ".NET Framework:");
        setCell("I29", "N/D");
        setCell("A30", "Flash Player:");
        setCell("B30", "N/D");
        setCell("G30", "Silverlight:");
        setCell("I30", "N/D");
        setCell("A31", "Otros:");
        setCell("B31", "N/D");
        setCell("A33", "Temperatura:");
        setCell("B33", "N/D");
        setCell("A34", "Humedad:");
        setCell("B34", "N/D");
        setCell("A35", "Energía:");
        setCell("B35", "N/D");
        setCell("A36", "Otros:");
        setCell("B36", "N/D");
        setCell("A38", "Razón Social / Nombre persona natural:");
        setCell("B38", device.supplier ?? "N/D");
        setCell("H38", "NIT / C.C.:");
        setCell("J38", "N/D");
        setCell("A39", "Fecha Compra:");
        setCell("B39", "N/D");
        setCell("D39", "Garantía:");
        setCell("F39", device.warranty == null ? "N/D" : device.warranty ? "Sí" : "No");
        setCell("H39", "Fecha Vencimiento Garantía:");
        setCell("J39", device.dateWarranty ?? "N/D");
        setCell("A40", "Nombre / Cargo Contacto:");
        setCell("B40", "N/D");
        setCell("G40", "Número Telefónico Celular:");
        setCell("I40", "N/D");
        setCell("A43", "Nombre y Cargo:");
        setCell("B43", device.technician ?? "N/D");
        setCell("G43", "Nombre y Cargo:");
        setCell("I43", device.mangerSystem ?? "N/D");
        setCell("A44", "Fecha:");
        setCell("B44", device.dateCreation ?? "N/D");
        setCell("G44", "Fecha:");
        setCell("I44", device.dateCreation2 ?? "N/D");
        setCell("A45", "Firma:");
        setCell("B45", device.technician ?? "N/D");
        setCell("G45", "Firma:");
        setCell("I45", device.mangerSystem ?? "N/D");

        //Bordes de las celdas
        const borderStyle = {
            top: { style: 'thin', color: { argb: 'FF000000' } },
            left: { style: 'thin', color: { argb: 'FF000000' } },
            bottom: { style: 'thin', color: { argb: 'FF000000' } },
            right: { style: 'thin', color: { argb: 'FF000000' } }
        };
        sheetlife_general.eachRow((row) => {
        row.eachCell({ includeEmpty: true }, (cell) => {
                cell.border = borderStyle;
            });
        });

        //Segunda Hoja
        const sheetlife_maintenance = book.addWorksheet(`F-INF-002-2 ${device.shield}`, {properties:{outlineLevelCol:1}});
        sheetlife_maintenance.mergeCells('A1:L2');
        sheetlife_maintenance.mergeCells('A3:B3');
        sheetlife_maintenance.mergeCells('C3:G3');
        sheetlife_maintenance.mergeCells('H3:I3');
        sheetlife_maintenance.mergeCells('J3:L3');
        sheetlife_maintenance.mergeCells('A4:L4');
        sheetlife_maintenance.mergeCells('B5:G5');

        //Construir maqueta



        //Guardar Archivo
        const nameFile = nameFiles(device.shield);
        await book.xlsx.writeFile(path.resolve('.reports/xlsx', nameFile));
        const pathFile = path.resolve('reports','xlsx',nameFile);
        return pathFile;
    } catch (error) {
        return error
    };
};


function nameFiles(shield:string, format:string = 'xlsx'):string {
    const date:Date = new Date();
    let nombre:string = `${shield}_${date.getFullYear()}${date.getMonth()}${date.getDate()}${date.getMilliseconds()}.${format}`;
    return nombre;
}