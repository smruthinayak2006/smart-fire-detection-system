/*
============================================================

ESP32 Smart Greenhouse Automation Dashboard
Sensor Data Model

============================================================
*/

import { STATUS } from "../config.js";

export default class SensorData {

    constructor(rawData = {}) {

        this.temperature = this.parseValue(rawData.temperature);

        this.humidity = this.parseValue(rawData.humidity);

        this.soilMoisture = this.parseValue(rawData.soil_moisture);

        this.pump = rawData.pump ?? false;

        this.fan = rawData.fan ?? false;

        this.growLight = rawData.grow_light ?? false;

        this.alarm = rawData.alarm ?? false;

        this.status =
            rawData.status || STATUS.OFFLINE;

        this.description =
            rawData.description ||
            "Waiting for ESP32...";

        this.ip =
            rawData.ip || "--";

        this.timestamp =
            rawData.timestamp ||
            new Date().toLocaleTimeString();

        this.online =
            rawData.online ??
            (this.status !== STATUS.OFFLINE);

        this.simulated =
            rawData.simulated ?? false;

    }

    parseValue(value) {

        if (
            value === null ||
            value === undefined ||
            value === ""
        ) {

            return null;

        }

        const parsed = Number(value);

        return Number.isFinite(parsed)
            ? parsed
            : null;

    }

    hasTemperature() {

        return this.temperature !== null;

    }

    hasHumidity() {

        return this.humidity !== null;

    }

    hasSoilMoisture() {

        return this.soilMoisture !== null;

    }

    isOnline() {

        return this.online;

    }

    isGood() {

        return this.status === STATUS.GOOD;

    }

    isModerate() {

        return this.status === STATUS.MODERATE;

    }

    isExtreme() {

        return this.status === STATUS.EXTREME;

    }

    isPumpRunning() {

        return this.pump;

    }

    isFanRunning() {

        return this.fan;

    }

    isGrowLightOn() {

        return this.growLight;

    }

    isAlarmActive() {

        return this.alarm;

    }

}