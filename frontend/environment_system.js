
/* =========================================================
   MYSTERYVERSE - 10 UNIQUE 3D ENVIRONMENTS
   File: frontend/environment_system.js
   PART 1 OF 2
========================================================= */

class MysteryEnvironmentSystem {

    constructor(scene, THREE) {

        this.scene = scene;
        this.THREE = THREE;

        this.currentLevel = null;
        this.environmentObjects = [];
        this.particleSystem = null;

        this.levels = {

            mansion: {
                name: "Haunted Mansion",
                color: 0x100d18,
                fog: 0x171020,
                density: 0.035,
                floor: 0x29232b,
                wall: 0x211a29,
                light: 0x8c6baf
            },

            museum: {
                name: "Abandoned Museum",
                color: 0x171714,
                fog: 0x29251c,
                density: 0.025,
                floor: 0x383329,
                wall: 0x302c25,
                light: 0xd1a45c
            },

            train: {
                name: "Midnight Train",
                color: 0x080e19,
                fog: 0x101b2b,
                density: 0.018,
                floor: 0x242b35,
                wall: 0x182333,
                light: 0x4d91c9
            },

            office: {
                name: "Corporate Office",
                color: 0x10151d,
                fog: 0x1a2634,
                density: 0.012,
                floor: 0x303945,
                wall: 0x202b38,
                light: 0x6ba9d8
            },

            laboratory: {
                name: "Underground Laboratory",
                color: 0x061416,
                fog: 0x0b292b,
                density: 0.025,
                floor: 0x1b3030,
                wall: 0x142b2c,
                light: 0x43e0ce
            },

            temple: {
                name: "Ancient Temple",
                color: 0x1b1209,
                fog: 0x382719,
                density: 0.035,
                floor: 0x493523,
                wall: 0x382817,
                light: 0xe2a94e
            },

            forest: {
                name: "Dark Forest",
                color: 0x061109,
                fog: 0x102517,
                density: 0.045,
                floor: 0x17251a,
                wall: 0x101e13,
                light: 0x548c48
            },

            hospital: {
                name: "Abandoned Hospital",
                color: 0x11151a,
                fog: 0x252d32,
                density: 0.035,
                floor: 0x343d40,
                wall: 0x283236,
                light: 0x8ebbc0
            },

            prison: {
                name: "Secret Prison",
                color: 0x100d0d,
                fog: 0x292020,
                density: 0.035,
                floor: 0x39302e,
                wall: 0x292020,
                light: 0xb45c4b
            },

            bunker: {
                name: "Underground Bunker",
                color: 0x101313,
                fog: 0x222a28,
                density: 0.025,
                floor: 0x343a36,
                wall: 0x252d29,
                light: 0x9aab83
            }
        };
    }

    clearEnvironment() {

        this.environmentObjects.forEach(object => {

            this.scene.remove(object);

            if (object.geometry) {
                object.geometry.dispose();
            }

            if (object.material) {

                if (Array.isArray(object.material)) {
                    object.material.forEach(m => m.dispose());
                } else {
                    object.material.dispose();
                }
            }
        });

        this.environmentObjects = [];

        if (this.particleSystem) {
            this.scene.remove(this.particleSystem);
            this.particleSystem = null;
        }
    }

    addObject(object) {

        this.scene.add(object);
        this.environmentObjects.push(object);

        return object;
    }

    createMaterial(color, roughness = 0.85) {

        return new this.THREE.MeshStandardMaterial({
            color: color,
            roughness: roughness,
            metalness: 0.15
        });
    }

    createBox(x, y, z, width, height, depth, color) {

        const geometry = new this.THREE.BoxGeometry(
            width,
            height,
            depth
        );

        const material = this.createMaterial(color);

        const mesh = new this.THREE.Mesh(
            geometry,
            material
        );

        mesh.position.set(x, y, z);

        mesh.castShadow = true;
        mesh.receiveShadow = true;

        return this.addObject(mesh);
    }

    createCylinder(x, y, z, radius, height, color) {

        const geometry = new this.THREE.CylinderGeometry(
            radius,
            radius,
            height,
            12
        );

        const material = this.createMaterial(color);

        const mesh = new this.THREE.Mesh(
            geometry,
            material
        );

        mesh.position.set(x, y, z);

        mesh.castShadow = true;

        return this.addObject(mesh);
    }

    createPointLight(color, intensity, x, y, z, distance = 14) {

        const light = new this.THREE.PointLight(
            color,
            intensity,
            distance
        );

        light.position.set(x, y, z);

        this.addObject(light);

        return light;
    }

    createRoom(config) {

        const T = this.THREE;

        // FLOOR
        this.createBox(
            0, -0.15, 0,
            12, 0.3, 12,
            config.floor
        );

        // BACK WALL
        this.createBox(
            0, 2.5, -6,
            12, 5, 0.3,
            config.wall
        );

        // LEFT WALL
        this.createBox(
            -6, 2.5, 0,
            0.3, 5, 12,
            config.wall
        );

        // RIGHT WALL
        this.createBox(
            6, 2.5, 0,
            0.3, 5, 12,
            config.wall
        );

        // CEILING
        this.createBox(
            0, 5.1, 0,
            12, 0.2, 12,
            config.wall
        );

        // MAIN LIGHT
        const ambient = new T.AmbientLight(
            config.light,
            0.35
        );

        this.addObject(ambient);

        this.createPointLight(
            config.light,
            2.0,
            0,
            3.8,
            0,
            20
        );
    }

    createEnvironment(levelId) {

        const config = this.levels[levelId];

        if (!config) {
            console.warn("Unknown MYSTERYVERSE level:", levelId);
            return;
        }

        this.clearEnvironment();

        this.currentLevel = levelId;

        this.scene.background = new this.THREE.Color(
            config.color
        );

        this.scene.fog = new this.THREE.FogExp2(
            config.fog,
            config.density
        );

        this.createRoom(config);


        // UNIQUE ENVIRONMENT DETAILS

        switch (levelId) {

            case "mansion":
                this.createMansion();
                break;

            case "museum":
                this.createMuseum();
                break;

            case "train":
                this.createTrain();
                break;

            case "office":
                this.createOffice();
                break;

            case "laboratory":
                this.createLaboratory();
                break;

            case "temple":
                this.createTemple();
                break;

            case "forest":
                this.createForest();
                break;

            case "hospital":
                this.createHospital();
                break;

            case "prison":
                this.createPrison();
                break;

            case "bunker":
                this.createBunker();
                break;
        }
    }

    createMansion() {

        // Haunted Mansion - fireplace and pillars
        this.createBox(-3, 1.5, -5.65, 2.2, 3, 0.25, 0x39232b);
        this.createBox(-3, 0.3, -5.45, 2.5, 0.35, 0.5, 0x170e12);

        for (let x of [-4.8, 4.8]) {
            this.createCylinder(x, 2.4, -4.8, 0.35, 4.8, 0x493443);
        }

        this.createPointLight(0xff4b1f, 1.8, -3, 1.3, -4.5, 8);

        // Broken furniture
        this.createBox(2, 0.5, -2, 2, 0.8, 0.8, 0x30201b);
        this.createBox(2, 1.1, -2, 1.5, 0.15, 0.7, 0x493027);
    }

    createMuseum() {

        // Display pedestals
        for (let x of [-3, 0, 3]) {

            this.createBox(x, 0.5, -2, 1.3, 1, 1.3, 0x82704d);

            this.createBox(
                x, 1.2, -2,
                0.8, 0.08, 0.8,
                0xc8a45d
            );
        }

        // Exhibition frames
        for (let x of [-4, 0, 4]) {

            this.createBox(
                x, 2.7, -5.75,
                1.8, 2.2, 0.15,
                0x9b7842
            );

            this.createBox(
                x, 2.7, -5.63,
                1.5, 1.9, 0.08,
                0x17191a
            );
        }

        this.createPointLight(0xffd18a, 1.5, 0, 4, -3, 12);
    }

    createTrain() {

        // Train windows
        for (let x of [-4, -1.5, 1.5, 4]) {

            this.createBox(
                x, 3, -5.78,
                1.5, 1.4, 0.12,
                0x17344c
            );

            this.createBox(
                x, 1.1, -4.5,
                1.6, 0.9, 2.1,
                0x273544
            );
        }

        // Seats
        for (let z of [-2, 1, 4]) {

            this.createBox(-3.5, 0.65, z, 1.5, 1.2, 1, 0x553b48);
            this.createBox(3.5, 0.65, z, 1.5, 1.2, 1, 0x553b48);
        }

        // Ceiling lights
        for (let z of [-3, 0, 3]) {

            this.createPointLight(
                0x74b9ff,
                1.2,
                0,
                4.5,
                z,
                7
            );
        }
    }

    createOffice() {

        // Executive desk
        this.createBox(0, 0.7, -2, 3.5, 0.25, 1.5, 0x493b32);
        this.createBox(0, 0.35, -2, 0.25, 0.7, 1.1, 0x292e37);

        // Computer monitor
        this.createBox(0, 1.5, -2.3, 1.2, 0.8, 0.12, 0x101820);

        // Cabinets
        for (let x of [-4.5, 4.5]) {

            this.createBox(
                x, 1.5, -4.8,
                1.3, 3, 1,
                0x35404a
            );
        }

        // Office windows
        this.createBox(0, 3, -5.78, 4, 2.3, 0.1, 0x263c52);

        this.createPointLight(0x8ecbff, 1.4, 0, 4, 0, 12);
    }

    createLaboratory() {

        // Laboratory equipment
        for (let x of [-4, 0, 4]) {

            this.createCylinder(
                x, 1.3, -2,
                0.45, 2.5,
                0x397d78
            );

            this.createPointLight(
                0x35ffe0,
                0.8,
                x,
                2,
                -2,
                5
            );
        }

        // Control panel
        this.createBox(0, 2, -5.65, 4, 1.5, 0.2, 0x263f43);

        // Work table
        this.createBox(0, 0.9, 1, 4, 0.2, 1.5, 0x455b5a);
        this.createBox(-1.7, 0.4, 1, 0.2, 0.8, 0.2, 0x263737);
        this.createBox(1.7, 0.4, 1, 0.2, 0.8, 0.2, 0x263737);
    }

    createTemple() {

        // Ancient pillars
        for (let x of [-4.5, -1.5, 1.5, 4.5]) {

            this.createCylinder(
                x, 2.2, -3.5,
                0.55, 4.4,
                0x80603b
            );
        }

        // Ancient altar
        this.createBox(0, 0.8, -2, 3, 1.2, 2, 0x987044);

        // Glowing artifact
        this.createPointLight(
            0xffae38,
            2.5,
            0,
            2.3,
            -2,
            9
        );

        this.createCylinder(
            0, 1.9, -2,
            0.35, 0.8,
            0xe0a43f
        );
    }

    createForest() {

        // Tree trunks and canopies
        for (let x of [-5, -3, 3, 5]) {

            this.createCylinder(
                x, 2, -3,
                0.35, 4,
                0x39271b
            );

            const geometry = new this.THREE.ConeGeometry(
                1.5, 3.5, 8
            );

            const material = this.createMaterial(0x153c20);

            const tree = new this.THREE.Mesh(
                geometry,
                material
            );

            tree.position.set(x, 4, -3);

            this.addObject(tree);
        }

        this.createPointLight(0x65a65c, 1.3, 0, 3, 0, 10);
    }

    createHospital() {

        // Hospital beds
        for (let x of [-3, 3]) {

            this.createBox(
                x, 0.7, -2,
                2.4, 0.25, 1.2,
                0xc4d1d1
            );

            this.createBox(
                x, 1.05, -2.5,
                0.9, 0.5, 0.9,
                0xe0e6e5
            );

            this.createBox(
                x, 0.35, -2,
                0.12, 0.7, 0.12,
                0x596568
            );
        }

        // Medical cabinet
        this.createBox(
            0, 1.6, -5.7,
            2, 3, 0.2,
            0x91a8aa
        );

        // Cold hospital light
        this.createPointLight(
            0x9defff,
            1.5,
            0,
            4,
            0,
            13
        );
    }

    createPrison() {

        // Prison bars
        for (let x = -5; x <= 5; x += 0.8) {

            this.createCylinder(
                x, 2.4, -3,
                0.045, 4.8,
                0x9a9992
            );
        }

        // Cell platform
        this.createBox(
            0, 0.6, -4.5,
            3, 0.3, 1.5,
            0x61534b
        );

        // Red warning light
        this.createPointLight(
            0xff3030,
            1.8,
            0,
            4,
            -4,
            10
        );

        // Metal table
        this.createBox(
            2.5, 0.8, 1,
            2, 0.15, 1,
            0x666c6c
        );
    }

    createBunker() {

        // Heavy metal storage doors
        this.createBox(
            0, 2.4, -5.7,
            4, 4.5, 0.3,
            0x45514b
        );

        // Door locking wheels
        this.createCylinder(
            0, 2.5, -5.4,
            0.65, 0.12,
            0xadb4a2
        );

        // Storage crates
        for (let x of [-4, 4]) {

            this.createBox(
                x, 0.7, -2,
                1.5, 1.4, 1.5,
                0x4c5848
            );

            this.createBox(
                x, 2.2, -2,
                1.2, 1.2, 1.2,
                0x59634d
            );
        }

        // Emergency lights
        this.createPointLight(
            0xffa34d,
            1.5,
            0,
            4,
            0,
            12
        );
    }

    setLevel(levelId) {
        this.createEnvironment(levelId);
    }

    getAvailableLevels() {
        return Object.keys(this.levels);
    }

    getCurrentLevel() {
        return this.currentLevel;
    }
}

  