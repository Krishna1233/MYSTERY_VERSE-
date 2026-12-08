// ============================================================
// MYSTERYVERSE - ADVANCED 3D ROOM SYSTEM
// ============================================================

(function () {
    "use strict";

    const THREE = window.THREE;

    if (!THREE) {
        console.error("MYSTERYVERSE: Three.js not loaded.");
        return;
    }

    // ========================================================
    // GLOBAL CONFIGURATION
    // ========================================================

    const CONFIG = {
        width: 22,
        depth: 20,
        wallHeight: 7,
        floorThickness: 0.35,
        enableShadows: true,
        mobileMode: false
    };

    const COLORS = {
        gold: 0xc5a15b,
        darkGold: 0x80612f,
        wood: 0x60432d,
        darkWood: 0x35251c,
        stone: 0x77736c,
        darkStone: 0x393a3d,
        metal: 0x68737b,
        black: 0x171a20,
        white: 0xe5e0d4,
        glass: 0x668da6,
        blue: 0x315c80,
        red: 0x803d38,
        green: 0x47694d
    };

    // ========================================================
    // MATERIAL CACHE
    // ========================================================

    const materialCache = new Map();

    function getMaterial(color, options = {}) {
        const key = [
            color,
            options.roughness ?? 0.82,
            options.metalness ?? 0.02,
            options.transparent ?? false,
            options.opacity ?? 1
        ].join("_");

        if (materialCache.has(key)) {
            return materialCache.get(key);
        }

        const material = new THREE.MeshStandardMaterial({
            color: color,
            roughness: options.roughness ?? 0.82,
            metalness: options.metalness ?? 0.02,
            transparent: options.transparent ?? false,
            opacity: options.opacity ?? 1
        });

        materialCache.set(key, material);

        return material;
    }

    // ========================================================
    // GROUP
    // ========================================================

    function createGroup(name) {
        const group = new THREE.Group();
        group.name = name || "MVRoomGroup";
        return group;
    }

    // ========================================================
    // BOX
    // ========================================================

    function box(
        parent,
        x, y, z,
        width, height, depth,
        color,
        options = {}
    ) {
        const geometry = new THREE.BoxGeometry(
            width,
            height,
            depth
        );

        const mesh = new THREE.Mesh(
            geometry,
            getMaterial(color, options)
        );

        mesh.position.set(x, y, z);

        mesh.castShadow = CONFIG.enableShadows;
        mesh.receiveShadow = true;

        if (options.rotationY) {
            mesh.rotation.y = options.rotationY;
        }

        if (options.rotationZ) {
            mesh.rotation.z = options.rotationZ;
        }

        if (options.name) {
            mesh.name = options.name;
        }

        parent.add(mesh);

        return mesh;
    }

    // ========================================================
    // CYLINDER
    // ========================================================

    function cylinder(
        parent,
        x, y, z,
        radiusTop,
        radiusBottom,
        height,
        color,
        segments = 16
    ) {
        const geometry = new THREE.CylinderGeometry(
            radiusTop,
            radiusBottom,
            height,
            segments
        );

        const mesh = new THREE.Mesh(
            geometry,
            getMaterial(color)
        );

        mesh.position.set(x, y, z);

        mesh.castShadow = CONFIG.enableShadows;
        mesh.receiveShadow = true;

        parent.add(mesh);

        return mesh;
    }

    // ========================================================
    // SPHERE
    // ========================================================

    function sphere(
        parent,
        x, y, z,
        radius,
        color,
        segments = 16
    ) {
        const geometry = new THREE.SphereGeometry(
            radius,
            segments,
            Math.max(8, Math.floor(segments * 0.7))
        );

        const mesh = new THREE.Mesh(
            geometry,
            getMaterial(color)
        );

        mesh.position.set(x, y, z);
        mesh.castShadow = CONFIG.enableShadows;

        parent.add(mesh);

        return mesh;
    }

    // ========================================================
    // FLOOR SYSTEM
    // ========================================================

    function createFloor(parent, color, style = "plain") {
        box(
            parent,
            0,
            -CONFIG.floorThickness / 2,
            0,
            CONFIG.width,
            CONFIG.floorThickness,
            CONFIG.depth,
            color
        );

        if (style === "wood") {
            for (let i = -9; i <= 9; i += 2) {
                box(
                    parent,
                    i, 0.015, 0,
                    0.045, 0.025, CONFIG.depth - 0.4,
                    0x34251d
                );
            }
        }

        if (style === "tiles") {
            for (let x = -9; x <= 9; x += 3) {
                box(
                    parent,
                    x, 0.015, 0,
                    0.035, 0.025, CONFIG.depth - 0.4,
                    0x33343a
                );
            }

            for (let z = -8; z <= 8; z += 3) {
                box(
                    parent,
                    0, 0.016, z,
                    CONFIG.width - 0.4, 0.025, 0.035,
                    0x33343a
                );
            }
        }

        if (style === "marble") {
            box(
                parent,
                0, 0.025, 0,
                8, 0.035, 8,
                0x77736b
            );
        }

        if (style === "carpet") {
            box(
                parent,
                0, 0.035, 0,
                9, 0.06, 7,
                0x642f32
            );

            box(
                parent,
                0, 0.07, 0,
                8.6, 0.025, 6.6,
                0xb08b55
            );
        }
    }

    // ========================================================
    // WALL SYSTEM
    // ========================================================

    function createWalls(parent, wallColor, trimColor) {
        const w = CONFIG.width;
        const d = CONFIG.depth;
        const h = CONFIG.wallHeight;

        // Back wall
        box(
            parent,
            0, h / 2, -d / 2,
            w, h, 0.35,
            wallColor
        );

        // Left wall
        box(
            parent,
            -w / 2, h / 2, 0,
            0.35, h, d,
            wallColor
        );

        // Right wall
        box(
            parent,
            w / 2, h / 2, 0,
            0.35, h, d,
            wallColor
        );

        // Front wall sections - entrance opening
        box(
            parent,
            -8, h / 2, d / 2,
            6, h, 0.35,
            wallColor
        );

        box(
            parent,
            8, h / 2, d / 2,
            6, h, 0.35,
            wallColor
        );

        // Entrance top beam
        box(
            parent,
            0, h - 0.7, d / 2,
            10, 1.4, 0.35,
            trimColor
        );

        // Back wall baseboard
        box(
            parent,
            0, 0.18, -d / 2 + 0.2,
            w - 0.5, 0.3, 0.18,
            trimColor
        );

        // Side wall baseboards
        box(
            parent,
            -w / 2 + 0.2, 0.18, 0,
            0.18, 0.3, d - 0.5,
            trimColor
        );

        box(
            parent,
            w / 2 - 0.2, 0.18, 0,
            0.18, 0.3, d - 0.5,
            trimColor
        );
    }

    // ========================================================
    // CEILING
    // ========================================================

    function createCeiling(parent, color, trimColor) {
        box(
            parent,
            0, CONFIG.wallHeight, 0,
            CONFIG.width, 0.3, CONFIG.depth,
            color
        );

        for (let z = -8; z <= 8; z += 4) {
            box(
                parent,
                0,
                CONFIG.wallHeight - 0.2,
                z,
                CONFIG.width,
                0.3,
                0.35,
                trimColor
            );
        }

        for (let x = -9; x <= 9; x += 6) {
            box(
                parent,
                x,
                CONFIG.wallHeight - 0.2,
                0,
                0.3,
                0.3,
                CONFIG.depth,
                trimColor
            );
        }
    }

    // ========================================================
    // LIGHTING
    // ========================================================

    function createLighting(parent, settings = {}) {
        const ambient = new THREE.AmbientLight(
            settings.ambientColor ?? 0xffffff,
            settings.ambientIntensity ?? 0.55
        );

        parent.add(ambient);

        const mainLight = new THREE.PointLight(
            settings.mainColor ?? 0xffd9a0,
            settings.mainIntensity ?? 1.5,
            32
        );

        mainLight.position.set(0, 5.7, 0);
        parent.add(mainLight);

        const fillLight = new THREE.PointLight(
            settings.fillColor ?? 0x9ab9d8,
            settings.fillIntensity ?? 0.45,
            25
        );

        fillLight.position.set(-7, 3.5, -5);
        parent.add(fillLight);

        return {
            ambient: ambient,
            main: mainLight,
            fill: fillLight
        };
    }

    // ========================================================
    // PILLARS
    // ========================================================

    function createPillar(parent, x, z, color, height = 6) {
        cylinder(
            parent,
            x, height / 2, z,
            0.42, 0.42, height,
            color,
            12
        );

        cylinder(
            parent,
            x, 0.2, z,
            0.65, 0.65, 0.4,
            COLORS.darkGold,
            12
        );

        cylinder(
            parent,
            x, height - 0.2, z,
            0.65, 0.65, 0.4,
            COLORS.darkGold,
            12
        );
    }

    // ========================================================
    // WINDOW
    // ========================================================

    function createWindow(
        parent,
        x, y, z,
        frameColor,
        glassColor
    ) {
        const group = createGroup("RoomWindow");

        box(
            group,
            0, 0, 0,
            3.4, 2.6, 0.12,
            frameColor
        );

        box(
            group,
            0, 0, 0.09,
            3.1, 2.3, 0.06,
            glassColor,
            { transparent: true, opacity: 0.78 }
        );

        box(
            group,
            0, 0, 0.16,
            0.12, 2.4, 0.12,
            frameColor
        );

        box(
            group,
            0, 0, 0.16,
            3.2, 0.12, 0.12,
            frameColor
        );

        group.position.set(x, y, z);

        parent.add(group);

        return group;
    }

    // ========================================================
    // DOOR
    // ========================================================

    function createDoor(parent, x, z, color) {
        const group = createGroup("RoomDoor");

        box(
            group,
            0, 2.25, 0,
            3.2, 4.5, 0.22,
            color
        );

        box(
            group,
            0, 2.25, 0.14,
            2.8, 4.1, 0.08,
            COLORS.darkWood
        );

        sphere(
            group,
            1.1, 2.2, 0.3,
            0.12,
            COLORS.gold
        );

        group.position.set(x, 0, z);

        parent.add(group);

        return group;
    }

    // ========================================================
    // WALL PANELS
    // ========================================================

    function createWallPanels(parent, color) {
        for (let x = -8; x <= 8; x += 4) {
            box(
                parent,
                x, 2.8, -9.78,
                2.8, 4.8, 0.12,
                color
            );
        }
    }

    // ========================================================
    // EXPORT CORE
    // ========================================================

    window.MVRoomCore = {
        CONFIG: CONFIG,
        COLORS: COLORS,

        box: box,
        cylinder: cylinder,
        sphere: sphere,

        createGroup: createGroup,
        createFloor: createFloor,
        createWalls: createWalls,
        createCeiling: createCeiling,
        createLighting: createLighting,
        createPillar: createPillar,
        createWindow: createWindow,
        createDoor: createDoor,
        createWallPanels: createWallPanels,

        getMaterial: getMaterial
    };

    console.log("MYSTERYVERSE Room Core Loaded.");

})();

// ============================================================
// MYSTERYVERSE - ADVANCED ROOM SYSTEM
// PART 2/4 - FURNITURE + FIRST FIVE ROOMS
// ============================================================

(function () {
    "use strict";

    const THREE = window.THREE;
    const C = window.MVRoomCore;

    if (!THREE || !C) {
        console.error("Room Core missing. Load PART 1 first.");
        return;
    }

    const {
        CONFIG, COLORS,
        box, cylinder, sphere,
        createGroup, createFloor,
        createWalls, createCeiling,
        createLighting, createPillar,
        createWindow, createDoor,
        createWallPanels
    } = C;

    // ========================================================
    // FURNITURE HELPERS
    // ========================================================

    function table(parent, x, z, color, name) {
        const g = createGroup(name || "InvestigationTable");

        // Table top
        box(g, 0, 1.35, 0, 4, 0.22, 2.2, color);

        // Decorative top surface
        box(g, 0, 1.48, 0, 3.8, 0.05, 2, COLORS.darkGold);

        // Four legs
        [-1.7, 1.7].forEach(function (lx) {
            [-0.85, 0.85].forEach(function (lz) {
                box(g, lx, 0.65, lz, 0.18, 1.3, 0.18, COLORS.darkWood);
            });
        });

        // Small drawer
        box(g, 0, 1.05, 1.02, 1.3, 0.4, 0.12, COLORS.wood);

        sphere(g, 0, 1.05, 1.12, 0.08, COLORS.gold);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function cabinet(parent, x, z, color, name) {
        const g = createGroup(name || "Cabinet");

        box(g, 0, 1.6, 0, 2.1, 3.2, 1.1, color);

        box(g, 0, 1.6, 0.58, 1.9, 2.9, 0.08, COLORS.darkWood);

        box(g, -0.46, 1.6, 0.65, 0.06, 2.7, 0.06, COLORS.gold);

        box(g, 0.46, 1.6, 0.65, 0.06, 2.7, 0.06, COLORS.gold);

        sphere(g, -0.15, 1.6, 0.72, 0.08, COLORS.gold);
        sphere(g, 0.15, 1.6, 0.72, 0.08, COLORS.gold);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function sofa(parent, x, z, color) {
        const g = createGroup("RoomSofa");

        box(g, 0, 0.65, 0, 3.2, 0.75, 1.35, color);

        box(g, 0, 1.3, -0.48, 3.2, 1.1, 0.35, color);

        box(g, -1.55, 0.95, 0, 0.35, 0.9, 1.35, COLORS.darkWood);
        box(g, 1.55, 0.95, 0, 0.35, 0.9, 1.35, COLORS.darkWood);

        [-1.2, 1.2].forEach(function (lx) {
            box(g, lx, 0.18, 0, 0.15, 0.36, 0.15, COLORS.darkWood);
        });

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function bookshelf(parent, x, z, color) {
        const g = createGroup("Bookshelf");

        box(g, 0, 2.3, 0, 3.2, 4.6, 0.65, color);

        for (let y = 0.6; y <= 4.1; y += 1.05) {
            box(g, 0, y, 0.38, 3.05, 0.12, 0.25, COLORS.darkGold);
        }

        const bookColors = [
            0x7e3535, 0x34516b, 0x66734a,
            0x9a7844, 0x59466c, 0x9a9a8c
        ];

        for (let shelf = 0; shelf < 4; shelf++) {
            for (let i = 0; i < 7; i++) {
                const height = 0.55 + (i % 3) * 0.13;

                box(
                    g,
                    -1.25 + i * 0.4,
                    0.95 + shelf * 1.05 + height / 2,
                    0.35,
                    0.28,
                    height,
                    0.35,
                    bookColors[(i + shelf) % bookColors.length]
                );
            }
        }

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function picture(parent, x, y, z, frameColor, imageColor) {
        const g = createGroup("WallPicture");

        box(g, 0, 0, 0, 2.5, 2.5, 0.2, frameColor);

        box(g, 0, 0, 0.13, 2.15, 2.15, 0.06, imageColor);

        box(g, 0, 0, 0.18, 0.12, 1.9, 0.04, COLORS.gold);

        g.position.set(x, y, z);
        parent.add(g);

        return g;
    }

    function computer(parent, x, z) {
        const g = createGroup("Computer");

        box(g, 0, 1.75, 0, 1.6, 1, 0.12, 0x242d38);

        box(g, 0, 1.75, 0.09, 1.42, 0.82, 0.04, 0x28647a);

        box(g, 0, 1.2, 0, 0.18, 0.3, 0.18, COLORS.metal);

        box(g, 0, 1.02, 0, 0.8, 0.08, 0.5, COLORS.metal);

        box(g, 0, 0.95, 0.65, 1.5, 0.08, 0.5, 0x333b43);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function lamp(parent, x, z, color) {
        const g = createGroup("DeskLamp");

        cylinder(g, 0, 1.55, 0, 0.35, 0.35, 0.12, COLORS.metal);

        cylinder(g, 0, 2.05, 0, 0.09, 0.09, 0.9, COLORS.metal);

        sphere(g, 0, 2.55, 0, 0.3, color);

        const light = new THREE.PointLight(color, 0.7, 7);
        light.position.set(0, 2.5, 0);
        g.add(light);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function evidence(parent, x, y, z, name, description, color, id) {
        const g = createGroup("Evidence_" + id);

        const object = box(
            g, 0, 0, 0,
            0.9, 0.12, 0.65,
            color
        );

        object.name = name;

        // Small gold marker
        sphere(g, 0.38, 0.16, 0.24, 0.09, COLORS.gold);

        g.position.set(x, y, z);

        g.userData.mysteryverse = {
            interactive: true,
            id: id,
            name: name,
            type: "evidence",
            description: description,
            evidenceId: id
        };

        parent.add(g);

        return g;
    }

    function baseRoom(parent, settings) {
        createFloor(
            parent,
            settings.floor,
            settings.floorStyle || "plain"
        );

        createWalls(
            parent,
            settings.wall,
            settings.trim
        );

        createCeiling(
            parent,
            settings.ceiling || settings.wall,
            settings.trim
        );

        createLighting(
            parent,
            settings.lighting || {}
        );

        if (settings.panels) {
            createWallPanels(parent, settings.panels);
        }
    }

    // ========================================================
    // ROOM 01 - THE LOCKED ROOM
    // ABANDONED MANSION
    // ========================================================

    function mansion(parent) {
        baseRoom(parent, {
            floor: 0x38291f,
            floorStyle: "wood",
            wall: 0x514136,
            trim: 0x9c7542,
            ceiling: 0x342920,
            panels: 0x594536,

            lighting: {
                ambientColor: 0xffd6a0,
                ambientIntensity: 0.35,
                mainColor: 0xffb76b,
                mainIntensity: 1.25,
                fillColor: 0x8292a8,
                fillIntensity: 0.22
            }
        });

        // Antique paintings
        picture(parent, -6, 3.6, -9.65, 0x9b7847, 0x493b34);
        picture(parent, 0, 3.6, -9.65, 0x9b7847, 0x6b5140);
        picture(parent, 6, 3.6, -9.65, 0x9b7847, 0x3b4d54);

        // Main investigation table
        table(parent, 0, -1, 0x63442b, "Mansion Investigation Table");

        // Sofa and cabinet
        sofa(parent, -6, 2, 0x573b36);
        cabinet(parent, 7, -5, 0x493021, "Antique Mansion Cabinet");

        // Window and locked door
        createWindow(parent, 6, 3.7, -9.55, 0x47372a, 0x26394a);
        createDoor(parent, 0, 9.72, 0x39271d);

        // Fireplace
        box(parent, -7, 1.7, -9.5, 3.3, 3.4, 0.5, 0x332824);
        box(parent, -7, 0.9, -9.15, 1.8, 1.5, 0.2, 0x8b4726);

        // Wall clock
        cylinder(parent, 8.8, 4.8, -9.35, 0.65, 0.65, 0.15, 0x9a7846);
        sphere(parent, 8.8, 4.8, -9.2, 0.48, 0xd8c69a);

        evidence(
            parent, -1, 1.85, -1,
            "Historical Document",
            "A historical document found on the investigation table.",
            0xd7c9a5,
            "mansion_document"
        );

        evidence(
            parent, 7, 1.9, -4,
            "Cabinet Record",
            "A record discovered near the antique cabinet.",
            0xb59c72,
            "mansion_record"
        );
    }

    // ========================================================
    // ROOM 02 - THE MISSING ARTIFACT
    // FORGOTTEN MUSEUM
    // ========================================================

    function museum(parent) {
        baseRoom(parent, {
            floor: 0x55514b,
            floorStyle: "marble",
            wall: 0x77736b,
            trim: 0xc5a568,
            ceiling: 0x625c52,

            lighting: {
                ambientColor: 0xffe5b5,
                ambientIntensity: 0.6,
                mainColor: 0xffe0a0,
                mainIntensity: 1.7,
                fillColor: 0xc0d9ed,
                fillIntensity: 0.5
            }
        });

        // Museum pillars
        [-8, 8].forEach(function (x) {
            [-6, 5].forEach(function (z) {
                createPillar(parent, x, z, 0xc1ad85, 6);
            });
        });

        // Central artifact pedestal
        cylinder(parent, 0, 0.75, 0, 1.5, 1.7, 1.5, 0x9d875d);

        cylinder(parent, 0, 1.65, 0, 1.05, 1.05, 0.3, 0xc4a45d);

        // Display cases
        [-6, 6].forEach(function (x) {
            box(parent, x, 1.5, -3, 2.5, 0.18, 2.5, 0x8d7c59);

            box(
                parent, x, 2.7, -3,
                2.3, 2.3, 2.3,
                0x7fa9b8,
                { transparent: true, opacity: 0.3 }
            );
        });

        // Museum wall exhibits
        picture(parent, -5, 3.7, -9.65, 0xb18c4f, 0x6c4b34);
        picture(parent, 0, 3.7, -9.65, 0xb18c4f, 0x365f70);
        picture(parent, 5, 3.7, -9.65, 0xb18c4f, 0x7c643d);

        // Security desk
        table(parent, 0, 6, 0x4b4135, "Museum Security Desk");
        computer(parent, 0, 6);

        evidence(
            parent, 0, 1.85, 0,
            "Empty Artifact Stand",
            "The central display pedestal is empty.",
            0xbba16a,
            "museum_empty_stand"
        );

        evidence(
            parent, -6, 1.8, -3,
            "Display Case Mark",
            "A suspicious mark is visible on the display case.",
            0xc4b58b,
            "museum_display_mark"
        );
    }

    // ========================================================
    // ROOM 03 - THE MIDNIGHT TRAIN
    // TRAIN COACH
    // ========================================================

    function train(parent) {
        baseRoom(parent, {
            floor: 0x252d36,
            floorStyle: "tiles",
            wall: 0x3b4651,
            trim: 0xb88c4f,
            ceiling: 0x28313c,

            lighting: {
                ambientColor: 0x9bb9dc,
                ambientIntensity: 0.32,
                mainColor: 0xb4d7ff,
                mainIntensity: 1.2,
                fillColor: 0x315c88,
                fillIntensity: 0.4
            }
        });

        // Train windows
        [-7, 0, 7].forEach(function (x) {
            createWindow(parent, x, 3.7, -9.55, 0x303b47, 0x0e2039);
        });

        // Passenger seating
        [-6, 0, 6].forEach(function (x) {
            sofa(parent, x, -4, 0x71413c);
            sofa(parent, x, 4, 0x71413c);
        });

        // Overhead luggage racks
        box(parent, 0, 4.9, -7, 16, 0.2, 1.1, 0x858d96);
        box(parent, 0, 4.9, 7, 16, 0.2, 1.1, 0x858d96);

        // Luggage
        box(parent, -6, 4.5, -7, 1.5, 0.7, 0.9, 0x59412d);
        box(parent, 6, 4.5, 7, 1.5, 0.7, 0.9, 0x473d34);

        // Coach lamps
        [-6, 0, 6].forEach(function (x) {
            cylinder(parent, x, 5.5, 0, 0.35, 0.35, 0.18, 0xe0d6a5);

            const light = new THREE.PointLight(0xffdf9a, 0.5, 8);
            light.position.set(x, 5.1, 0);
            parent.add(light);
        });

        // Passenger service table
        table(parent, -7, 7, 0x514131, "Train Service Counter");

        // Briefcase
        evidence(
            parent, 2, 0.55, 0,
            "Confidential Briefcase",
            "A briefcase left inside the train coach.",
            0x59412d,
            "train_briefcase"
        );

        evidence(
            parent, -7, 1.85, 7,
            "Passenger Ticket",
            "A passenger ticket found near the service counter.",
            0xe0d7bf,
            "train_ticket"
        );
    }

    // ========================================================
    // ROOM 04 - THE HIDDEN LABORATORY
    // UNDERGROUND RESEARCH FACILITY
    // ========================================================

    function laboratory(parent) {
        baseRoom(parent, {
            floor: 0x202c32,
            floorStyle: "tiles",
            wall: 0x344d55,
            trim: 0x4caaa5,
            ceiling: 0x25363b,

            lighting: {
                ambientColor: 0x9dd8d9,
                ambientIntensity: 0.4,
                mainColor: 0x55dce9,
                mainIntensity: 1.7,
                fillColor: 0x3a8297,
                fillIntensity: 0.5
            }
        });

        // Lab workstations
        [-6, 0, 6].forEach(function (x) {
            table(parent, x, -5, 0x53646a, "Laboratory Workstation");
            computer(parent, x, -5);
            lamp(parent, x + 1, -5, 0x64e4e7);
        });

        // Storage cabinets
        cabinet(parent, -8, 2, 0x42565d, "Lab Cabinet A");
        cabinet(parent, 8, 2, 0x42565d, "Lab Cabinet B");

        // Chemical tanks
        [-4, 4].forEach(function (x) {
            cylinder(parent, x, 1.8, 3, 0.7, 0.7, 3.6, 0x317d83);
            cylinder(parent, x, 3.7, 3, 0.75, 0.75, 0.18, 0x8bb8b5);
        });

        // Central experiment platform
        box(parent, 0, 0.65, 1, 4.5, 1.3, 3.5, 0x4a6268);

        // Warning indicators
        sphere(parent, -9, 6, -9, 0.18, 0xff3838);
        sphere(parent, 9, 6, -9, 0.18, 0x44ffb0);

        evidence(
            parent, 0, 1.4, 1,
            "Laboratory Sample",
            "An unidentified sample on the experiment platform.",
            0x61c5b6,
            "lab_sample"
        );

        evidence(
            parent, -8, 1.85, 2,
            "Research Record",
            "A research record stored near the laboratory cabinet.",
            0xc9d2d1,
            "lab_record"
        );
    }

    // ========================================================
    // ROOM 05 - THE VANISHING PAINTING
    // ROYAL ART GALLERY
    // ========================================================

    function gallery(parent) {
        baseRoom(parent, {
            floor: 0x57493e,
            floorStyle: "marble",
            wall: 0x786653,
            trim: 0xd4b26d,
            ceiling: 0x5a4a3a,
            panels: 0x8a765f,

            lighting: {
                ambientColor: 0xffe4b3,
                ambientIntensity: 0.5,
                mainColor: 0xffdf9a,
                mainIntensity: 1.8,
                fillColor: 0xf0c98b,
                fillIntensity: 0.4
            }
        });

        // Royal pillars
        [-9, 9].forEach(function (x) {
            [-6, 6].forEach(function (z) {
                createPillar(parent, x, z, 0xd2b779, 6);
            });
        });

        // Gallery paintings
        [-6, 0, 6].forEach(function (x, i) {
            const colors = [0x714a3b, 0x365c70, 0x827044];

            picture(
                parent,
                x, 3.8, -9.65,
                0xc29a4f,
                colors[i]
            );
        });

        picture(parent, -9.65, 3.5, 0, 0xc29a4f, 0x725340);
        picture(parent, 9.65, 3.5, 0, 0xc29a4f, 0x4e6570);

        // Central display platform
        box(parent, 0, 0.45, 0, 4.5, 0.9, 3.5, 0xb59b6a);

        // Display barriers
        [-4, 4].forEach(function (x) {
            cylinder(parent, x, 0.65, 3, 0.12, 0.12, 1.3, 0xb99752);
        });

        // Empty painting location
        evidence(
            parent, 0, 3.8, -9.3,
            "Empty Painting Frame",
            "The central painting frame is empty.",
            0x282b2d,
            "gallery_empty_frame"
        );

        evidence(
            parent, 0, 1.1, 0,
            "Gallery Display Record",
            "An exhibition record found near the central pedestal.",
            0xd6c6a2,
            "gallery_record"
        );
    }

    // ========================================================
    // EXPORT FURNITURE AND FIRST FIVE ROOMS
    // ========================================================

    window.MVRoomDecor = {
        table: table,
        cabinet: cabinet,
        sofa: sofa,
        bookshelf: bookshelf,
        picture: picture,
        computer: computer,
        lamp: lamp,
        evidence: evidence,
        baseRoom: baseRoom
    };

    window.MVRoomEnvironments = {
        mansion: mansion,
        museum: museum,
        train: train,
        laboratory: laboratory,
        gallery: gallery
    };

    console.log(
        "MYSTERYVERSE PART 2 Loaded: First five environments ready."
    );

})();

// ============================================================
// MYSTERYVERSE - ADVANCED ROOM SYSTEM
// PART 2/4 - FURNITURE + FIRST FIVE ROOMS
// ============================================================

(function () {
    "use strict";

    const THREE = window.THREE;
    const C = window.MVRoomCore;

    if (!THREE || !C) {
        console.error("Room Core missing. Load PART 1 first.");
        return;
    }

    const {
        CONFIG, COLORS,
        box, cylinder, sphere,
        createGroup, createFloor,
        createWalls, createCeiling,
        createLighting, createPillar,
        createWindow, createDoor,
        createWallPanels
    } = C;

    // ========================================================
    // FURNITURE HELPERS
    // ========================================================

    function table(parent, x, z, color, name) {
        const g = createGroup(name || "InvestigationTable");

        // Table top
        box(g, 0, 1.35, 0, 4, 0.22, 2.2, color);

        // Decorative top surface
        box(g, 0, 1.48, 0, 3.8, 0.05, 2, COLORS.darkGold);

        // Four legs
        [-1.7, 1.7].forEach(function (lx) {
            [-0.85, 0.85].forEach(function (lz) {
                box(g, lx, 0.65, lz, 0.18, 1.3, 0.18, COLORS.darkWood);
            });
        });

        // Small drawer
        box(g, 0, 1.05, 1.02, 1.3, 0.4, 0.12, COLORS.wood);

        sphere(g, 0, 1.05, 1.12, 0.08, COLORS.gold);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function cabinet(parent, x, z, color, name) {
        const g = createGroup(name || "Cabinet");

        box(g, 0, 1.6, 0, 2.1, 3.2, 1.1, color);

        box(g, 0, 1.6, 0.58, 1.9, 2.9, 0.08, COLORS.darkWood);

        box(g, -0.46, 1.6, 0.65, 0.06, 2.7, 0.06, COLORS.gold);

        box(g, 0.46, 1.6, 0.65, 0.06, 2.7, 0.06, COLORS.gold);

        sphere(g, -0.15, 1.6, 0.72, 0.08, COLORS.gold);
        sphere(g, 0.15, 1.6, 0.72, 0.08, COLORS.gold);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function sofa(parent, x, z, color) {
        const g = createGroup("RoomSofa");

        box(g, 0, 0.65, 0, 3.2, 0.75, 1.35, color);

        box(g, 0, 1.3, -0.48, 3.2, 1.1, 0.35, color);

        box(g, -1.55, 0.95, 0, 0.35, 0.9, 1.35, COLORS.darkWood);
        box(g, 1.55, 0.95, 0, 0.35, 0.9, 1.35, COLORS.darkWood);

        [-1.2, 1.2].forEach(function (lx) {
            box(g, lx, 0.18, 0, 0.15, 0.36, 0.15, COLORS.darkWood);
        });

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function bookshelf(parent, x, z, color) {
        const g = createGroup("Bookshelf");

        box(g, 0, 2.3, 0, 3.2, 4.6, 0.65, color);

        for (let y = 0.6; y <= 4.1; y += 1.05) {
            box(g, 0, y, 0.38, 3.05, 0.12, 0.25, COLORS.darkGold);
        }

        const bookColors = [
            0x7e3535, 0x34516b, 0x66734a,
            0x9a7844, 0x59466c, 0x9a9a8c
        ];

        for (let shelf = 0; shelf < 4; shelf++) {
            for (let i = 0; i < 7; i++) {
                const height = 0.55 + (i % 3) * 0.13;

                box(
                    g,
                    -1.25 + i * 0.4,
                    0.95 + shelf * 1.05 + height / 2,
                    0.35,
                    0.28,
                    height,
                    0.35,
                    bookColors[(i + shelf) % bookColors.length]
                );
            }
        }

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function picture(parent, x, y, z, frameColor, imageColor) {
        const g = createGroup("WallPicture");

        box(g, 0, 0, 0, 2.5, 2.5, 0.2, frameColor);

        box(g, 0, 0, 0.13, 2.15, 2.15, 0.06, imageColor);

        box(g, 0, 0, 0.18, 0.12, 1.9, 0.04, COLORS.gold);

        g.position.set(x, y, z);
        parent.add(g);

        return g;
    }

    function computer(parent, x, z) {
        const g = createGroup("Computer");

        box(g, 0, 1.75, 0, 1.6, 1, 0.12, 0x242d38);

        box(g, 0, 1.75, 0.09, 1.42, 0.82, 0.04, 0x28647a);

        box(g, 0, 1.2, 0, 0.18, 0.3, 0.18, COLORS.metal);

        box(g, 0, 1.02, 0, 0.8, 0.08, 0.5, COLORS.metal);

        box(g, 0, 0.95, 0.65, 1.5, 0.08, 0.5, 0x333b43);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function lamp(parent, x, z, color) {
        const g = createGroup("DeskLamp");

        cylinder(g, 0, 1.55, 0, 0.35, 0.35, 0.12, COLORS.metal);

        cylinder(g, 0, 2.05, 0, 0.09, 0.09, 0.9, COLORS.metal);

        sphere(g, 0, 2.55, 0, 0.3, color);

        const light = new THREE.PointLight(color, 0.7, 7);
        light.position.set(0, 2.5, 0);
        g.add(light);

        g.position.set(x, 0, z);
        parent.add(g);

        return g;
    }

    function evidence(parent, x, y, z, name, description, color, id) {
        const g = createGroup("Evidence_" + id);

        const object = box(
            g, 0, 0, 0,
            0.9, 0.12, 0.65,
            color
        );

        object.name = name;

        // Small gold marker
        sphere(g, 0.38, 0.16, 0.24, 0.09, COLORS.gold);

        g.position.set(x, y, z);

        g.userData.mysteryverse = {
            interactive: true,
            id: id,
            name: name,
            type: "evidence",
            description: description,
            evidenceId: id
        };

        parent.add(g);

        return g;
    }

    function baseRoom(parent, settings) {
        createFloor(
            parent,
            settings.floor,
            settings.floorStyle || "plain"
        );

        createWalls(
            parent,
            settings.wall,
            settings.trim
        );

        createCeiling(
            parent,
            settings.ceiling || settings.wall,
            settings.trim
        );

        createLighting(
            parent,
            settings.lighting || {}
        );

        if (settings.panels) {
            createWallPanels(parent, settings.panels);
        }
    }

    // ========================================================
    // ROOM 01 - THE LOCKED ROOM
    // ABANDONED MANSION
    // ========================================================

    function mansion(parent) {
        baseRoom(parent, {
            floor: 0x38291f,
            floorStyle: "wood",
            wall: 0x514136,
            trim: 0x9c7542,
            ceiling: 0x342920,
            panels: 0x594536,

            lighting: {
                ambientColor: 0xffd6a0,
                ambientIntensity: 0.35,
                mainColor: 0xffb76b,
                mainIntensity: 1.25,
                fillColor: 0x8292a8,
                fillIntensity: 0.22
            }
        });

        // Antique paintings
        picture(parent, -6, 3.6, -9.65, 0x9b7847, 0x493b34);
        picture(parent, 0, 3.6, -9.65, 0x9b7847, 0x6b5140);
        picture(parent, 6, 3.6, -9.65, 0x9b7847, 0x3b4d54);

        // Main investigation table
        table(parent, 0, -1, 0x63442b, "Mansion Investigation Table");

        // Sofa and cabinet
        sofa(parent, -6, 2, 0x573b36);
        cabinet(parent, 7, -5, 0x493021, "Antique Mansion Cabinet");

        // Window and locked door
        createWindow(parent, 6, 3.7, -9.55, 0x47372a, 0x26394a);
        createDoor(parent, 0, 9.72, 0x39271d);

        // Fireplace
        box(parent, -7, 1.7, -9.5, 3.3, 3.4, 0.5, 0x332824);
        box(parent, -7, 0.9, -9.15, 1.8, 1.5, 0.2, 0x8b4726);

        // Wall clock
        cylinder(parent, 8.8, 4.8, -9.35, 0.65, 0.65, 0.15, 0x9a7846);
        sphere(parent, 8.8, 4.8, -9.2, 0.48, 0xd8c69a);

        evidence(
            parent, -1, 1.85, -1,
            "Historical Document",
            "A historical document found on the investigation table.",
            0xd7c9a5,
            "mansion_document"
        );

        evidence(
            parent, 7, 1.9, -4,
            "Cabinet Record",
            "A record discovered near the antique cabinet.",
            0xb59c72,
            "mansion_record"
        );
    }

    // ========================================================
    // ROOM 02 - THE MISSING ARTIFACT
    // FORGOTTEN MUSEUM
    // ========================================================

    function museum(parent) {
        baseRoom(parent, {
            floor: 0x55514b,
            floorStyle: "marble",
            wall: 0x77736b,
            trim: 0xc5a568,
            ceiling: 0x625c52,

            lighting: {
                ambientColor: 0xffe5b5,
                ambientIntensity: 0.6,
                mainColor: 0xffe0a0,
                mainIntensity: 1.7,
                fillColor: 0xc0d9ed,
                fillIntensity: 0.5
            }
        });

        // Museum pillars
        [-8, 8].forEach(function (x) {
            [-6, 5].forEach(function (z) {
                createPillar(parent, x, z, 0xc1ad85, 6);
            });
        });

        // Central artifact pedestal
        cylinder(parent, 0, 0.75, 0, 1.5, 1.7, 1.5, 0x9d875d);

        cylinder(parent, 0, 1.65, 0, 1.05, 1.05, 0.3, 0xc4a45d);

        // Display cases
        [-6, 6].forEach(function (x) {
            box(parent, x, 1.5, -3, 2.5, 0.18, 2.5, 0x8d7c59);

            box(
                parent, x, 2.7, -3,
                2.3, 2.3, 2.3,
                0x7fa9b8,
                { transparent: true, opacity: 0.3 }
            );
        });

        // Museum wall exhibits
        picture(parent, -5, 3.7, -9.65, 0xb18c4f, 0x6c4b34);
        picture(parent, 0, 3.7, -9.65, 0xb18c4f, 0x365f70);
        picture(parent, 5, 3.7, -9.65, 0xb18c4f, 0x7c643d);

        // Security desk
        table(parent, 0, 6, 0x4b4135, "Museum Security Desk");
        computer(parent, 0, 6);

        evidence(
            parent, 0, 1.85, 0,
            "Empty Artifact Stand",
            "The central display pedestal is empty.",
            0xbba16a,
            "museum_empty_stand"
        );

        evidence(
            parent, -6, 1.8, -3,
            "Display Case Mark",
            "A suspicious mark is visible on the display case.",
            0xc4b58b,
            "museum_display_mark"
        );
    }

    // ========================================================
    // ROOM 03 - THE MIDNIGHT TRAIN
    // TRAIN COACH
    // ========================================================

    function train(parent) {
        baseRoom(parent, {
            floor: 0x252d36,
            floorStyle: "tiles",
            wall: 0x3b4651,
            trim: 0xb88c4f,
            ceiling: 0x28313c,

            lighting: {
                ambientColor: 0x9bb9dc,
                ambientIntensity: 0.32,
                mainColor: 0xb4d7ff,
                mainIntensity: 1.2,
                fillColor: 0x315c88,
                fillIntensity: 0.4
            }
        });

        // Train windows
        [-7, 0, 7].forEach(function (x) {
            createWindow(parent, x, 3.7, -9.55, 0x303b47, 0x0e2039);
        });

        // Passenger seating
        [-6, 0, 6].forEach(function (x) {
            sofa(parent, x, -4, 0x71413c);
            sofa(parent, x, 4, 0x71413c);
        });

        // Overhead luggage racks
        box(parent, 0, 4.9, -7, 16, 0.2, 1.1, 0x858d96);
        box(parent, 0, 4.9, 7, 16, 0.2, 1.1, 0x858d96);

        // Luggage
        box(parent, -6, 4.5, -7, 1.5, 0.7, 0.9, 0x59412d);
        box(parent, 6, 4.5, 7, 1.5, 0.7, 0.9, 0x473d34);

        // Coach lamps
        [-6, 0, 6].forEach(function (x) {
            cylinder(parent, x, 5.5, 0, 0.35, 0.35, 0.18, 0xe0d6a5);

            const light = new THREE.PointLight(0xffdf9a, 0.5, 8);
            light.position.set(x, 5.1, 0);
            parent.add(light);
        });

        // Passenger service table
        table(parent, -7, 7, 0x514131, "Train Service Counter");

        // Briefcase
        evidence(
            parent, 2, 0.55, 0,
            "Confidential Briefcase",
            "A briefcase left inside the train coach.",
            0x59412d,
            "train_briefcase"
        );

        evidence(
            parent, -7, 1.85, 7,
            "Passenger Ticket",
            "A passenger ticket found near the service counter.",
            0xe0d7bf,
            "train_ticket"
        );
    }

    // ========================================================
    // ROOM 04 - THE HIDDEN LABORATORY
    // UNDERGROUND RESEARCH FACILITY
    // ========================================================

    function laboratory(parent) {
        baseRoom(parent, {
            floor: 0x202c32,
            floorStyle: "tiles",
            wall: 0x344d55,
            trim: 0x4caaa5,
            ceiling: 0x25363b,

            lighting: {
                ambientColor: 0x9dd8d9,
                ambientIntensity: 0.4,
                mainColor: 0x55dce9,
                mainIntensity: 1.7,
                fillColor: 0x3a8297,
                fillIntensity: 0.5
            }
        });

        // Lab workstations
        [-6, 0, 6].forEach(function (x) {
            table(parent, x, -5, 0x53646a, "Laboratory Workstation");
            computer(parent, x, -5);
            lamp(parent, x + 1, -5, 0x64e4e7);
        });

        // Storage cabinets
        cabinet(parent, -8, 2, 0x42565d, "Lab Cabinet A");
        cabinet(parent, 8, 2, 0x42565d, "Lab Cabinet B");

        // Chemical tanks
        [-4, 4].forEach(function (x) {
            cylinder(parent, x, 1.8, 3, 0.7, 0.7, 3.6, 0x317d83);
            cylinder(parent, x, 3.7, 3, 0.75, 0.75, 0.18, 0x8bb8b5);
        });

        // Central experiment platform
        box(parent, 0, 0.65, 1, 4.5, 1.3, 3.5, 0x4a6268);

        // Warning indicators
        sphere(parent, -9, 6, -9, 0.18, 0xff3838);
        sphere(parent, 9, 6, -9, 0.18, 0x44ffb0);

        evidence(
            parent, 0, 1.4, 1,
            "Laboratory Sample",
            "An unidentified sample on the experiment platform.",
            0x61c5b6,
            "lab_sample"
        );

        evidence(
            parent, -8, 1.85, 2,
            "Research Record",
            "A research record stored near the laboratory cabinet.",
            0xc9d2d1,
            "lab_record"
        );
    }

    // ========================================================
    // ROOM 05 - THE VANISHING PAINTING
    // ROYAL ART GALLERY
    // ========================================================

    function gallery(parent) {
        baseRoom(parent, {
            floor: 0x57493e,
            floorStyle: "marble",
            wall: 0x786653,
            trim: 0xd4b26d,
            ceiling: 0x5a4a3a,
            panels: 0x8a765f,

            lighting: {
                ambientColor: 0xffe4b3,
                ambientIntensity: 0.5,
                mainColor: 0xffdf9a,
                mainIntensity: 1.8,
                fillColor: 0xf0c98b,
                fillIntensity: 0.4
            }
        });

        // Royal pillars
        [-9, 9].forEach(function (x) {
            [-6, 6].forEach(function (z) {
                createPillar(parent, x, z, 0xd2b779, 6);
            });
        });

        // Gallery paintings
        [-6, 0, 6].forEach(function (x, i) {
            const colors = [0x714a3b, 0x365c70, 0x827044];

            picture(
                parent,
                x, 3.8, -9.65,
                0xc29a4f,
                colors[i]
            );
        });

        picture(parent, -9.65, 3.5, 0, 0xc29a4f, 0x725340);
        picture(parent, 9.65, 3.5, 0, 0xc29a4f, 0x4e6570);

        // Central display platform
        box(parent, 0, 0.45, 0, 4.5, 0.9, 3.5, 0xb59b6a);

        // Display barriers
        [-4, 4].forEach(function (x) {
            cylinder(parent, x, 0.65, 3, 0.12, 0.12, 1.3, 0xb99752);
        });

        // Empty painting location
        evidence(
            parent, 0, 3.8, -9.3,
            "Empty Painting Frame",
            "The central painting frame is empty.",
            0x282b2d,
            "gallery_empty_frame"
        );

        evidence(
            parent, 0, 1.1, 0,
            "Gallery Display Record",
            "An exhibition record found near the central pedestal.",
            0xd6c6a2,
            "gallery_record"
        );
    }

    // ========================================================
    // EXPORT FURNITURE AND FIRST FIVE ROOMS
    // ========================================================

    window.MVRoomDecor = {
        table: table,
        cabinet: cabinet,
        sofa: sofa,
        bookshelf: bookshelf,
        picture: picture,
        computer: computer,
        lamp: lamp,
        evidence: evidence,
        baseRoom: baseRoom
    };

    window.MVRoomEnvironments = {
        mansion: mansion,
        museum: museum,
        train: train,
        laboratory: laboratory,
        gallery: gallery
    };

    console.log(
        "MYSTERYVERSE PART 2 Loaded: First five environments ready."
    );

})();


// ============================================================
// MYSTERYVERSE - PART 4/4
// ROOM CONTROLLER + LEVEL DETECTION + INTERACTION SUPPORT
// ============================================================

(function () {
    "use strict";

    const Core = window.MVRoomCore;
    const Decor = window.MVRoomDecor;
    const Environments = window.MVRoomEnvironments;

    if (!Core || !Decor || !Environments) {
        console.error("MYSTERYVERSE: Room system parts missing.");
        return;
    }

    const LEVELS = {
        "the missing artifact": "museum",
        "forgotten museum": "museum",

        "the locked room": "mansion",
        "abandoned mansion": "mansion",

        "the midnight train": "train",
        "old railway station": "train",

        "the hidden laboratory": "laboratory",
        "underground research facility": "laboratory",

        "the vanishing painting": "gallery",
        "royal art gallery": "gallery",

        "the mountain disappearance": "mountain",
        "mountain guest house": "mountain",

        "the silent library": "library",
        "ancient city library": "library",

        "the corporate secret": "office",
        "glass tower office": "office",

        "the deserted lighthouse": "lighthouse",
        "coastal lighthouse": "lighthouse",

        "the forgotten photograph": "photography",
        "historic photography studio": "photography"
    };

    let activeRoom = null;
    let activeScene = null;
    let activeRoomType = null;

    function normalize(value) {
        return String(value || "").trim().toLowerCase();
    }

    function detectLevel(caseData) {
        if (typeof caseData === "string") {
            const key = normalize(caseData);
            return LEVELS[key] || "museum";
        }

        caseData = caseData || {};

        const caseName =
            caseData.case_type ||
            caseData.title ||
            caseData.name ||
            caseData.caseName ||
            "";

        const location =
            caseData.location ||
            caseData.place ||
            "";

        return (
            LEVELS[normalize(caseName)] ||
            LEVELS[normalize(location)] ||
            "museum"
        );
    }

    function clearOldRoom() {
        if (!activeRoom) return;

        activeRoom.traverse(function (object) {
            if (object.geometry && object.geometry.dispose) {
                object.geometry.dispose();
            }
        });

        if (activeRoom.parent) {
            activeRoom.parent.remove(activeRoom);
        }

        activeRoom = null;
        activeRoomType = null;
    }

    function getEvidenceObjects(room) {
        const results = [];

        if (!room) return results;

        room.traverse(function (object) {
            const data =
                object.userData &&
                object.userData.mysteryverse;

            if (data && data.interactive) {
                results.push({
                    object: object,
                    id: data.id,
                    name: data.name,
                    type: data.type,
                    description: data.description,
                    evidenceId: data.evidenceId
                });
            }
        });

        return results;
    }

    function getInteractiveObject(object) {
        let current = object;

        while (current) {
            const data =
                current.userData &&
                current.userData.mysteryverse;

            if (data && data.interactive) {
                return {
                    object: current,
                    data: data
                };
            }

            current = current.parent;
        }

        return null;
    }

    function build(scene, caseData, options) {
        options = options || {};

        if (!scene || !scene.add) {
            console.error("MYSTERYVERSE: Valid THREE.Scene required.");
            return null;
        }

        const roomType = detectLevel(caseData);
        const builder = Environments[roomType];

        if (typeof builder !== "function") {
            console.error("MYSTERYVERSE: Environment missing:", roomType);
            return null;
        }

        if (activeScene && activeScene !== scene) {
            clearOldRoom();
        } else {
            clearOldRoom();
        }

        activeScene = scene;

        const roomGroup = new THREE.Group();
        roomGroup.name = "MYSTERYVERSE_ROOM_" + roomType;

        scene.add(roomGroup);

        try {
            builder(roomGroup);
        } catch (error) {
            scene.remove(roomGroup);
            console.error("MYSTERYVERSE room creation failed:", error);
            return null;
        }

        activeRoom = roomGroup;
        activeRoomType = roomType;

        const evidence = getEvidenceObjects(roomGroup);

        const result = {
            success: true,
            roomType: roomType,
            group: roomGroup,
            evidence: evidence,
            evidenceCount: evidence.length
        };

        if (typeof options.onRoomLoaded === "function") {
            options.onRoomLoaded(result);
        }

        console.log(
            "MYSTERYVERSE room loaded:",
            roomType,
            "Interactive objects:",
            evidence.length
        );

        return result;
    }

    function getCurrentRoom() {
        return activeRoom;
    }

    function getCurrentRoomType() {
        return activeRoomType;
    }

    function getCurrentEvidence() {
        return getEvidenceObjects(activeRoom);
    }

    function dispose() {
        clearOldRoom();
        activeScene = null;
    }

    window.MysteryRoomSystem = {
        build: build,
        detectLevel: detectLevel,
        getCurrentRoom: getCurrentRoom,
        getCurrentRoomType: getCurrentRoomType,
        getCurrentEvidence: getCurrentEvidence,
        getInteractiveObject: getInteractiveObject,
        dispose: dispose,
        levels: LEVELS
    };

    console.log("MYSTERYVERSE Room System Ready.");
})();
