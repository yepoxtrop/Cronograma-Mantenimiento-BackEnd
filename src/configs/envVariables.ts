import dotenv from "dotenv";
dotenv.config();

export const DATABASE_URL: String = process.env.DATABASE_URL;
export const DATABASE_URL_INVENTORY: String = process.env.DATABASE_URL_INVETARY;