
/* =========================================================
   MYSTERYVERSE - ROOM ENVIRONMENTS
   10 UNIQUE 3D INVESTIGATION ROOMS
   PART 1 OF 3
========================================================= */

(function (global) {
    "use strict";

    function MysteryRoomEnvironments(scene, THREE, camera, renderer) {

        this.scene = scene;
        this.THREE = THREE;
        this.camera = camera || null;
        this.renderer = renderer || null;

        this.group = null;
        this.currentLevel = null;
        this.clues = [];
        this.raycaster = new THREE.Raycaster();
        this.pointer = new THREE.Vector2();

        this.themes = {

            mansion: {
                wall: 0x30202a,
                floor: 0x30201b,
                accent: 0x8b4242,
                light: 0xff7755,
                fog: 0x10090d
            },

            museum: {
                wall: 0x373126,
                floor: 0x4b4030,
                accent: 0xc5a45d,
                light: 0xffd58a,
                fog: 0x17130d
            },

            train: {
                wall: 0x202b38,
                floor: 0x303844,
                accent: 0x638eb5,
                light: 0x88bfff,
                fog: 0x090f19
            },

            office: {
                wall: 0x263746,
                floor: 0x343d48,
                accent: 0x4c9ac0,
                light: 0x80d5ff,
                fog: 0x0b121b
            },

            laboratory: {
                wall: 0x193536,
                floor: 0x253c3c,
                accent: 0x35d9c0,
                light: 0x64ffe5,
                fog: 0x071515
            },

            temple: {
                wall: 0x49351e,
                floor: 0x3a2a18,
                accent: 0xd2a04d,
                light: 0xffcc70,
                fog: 0x1a1008
            },

            forest: {
                wall: 0x17291b,
                floor: 0x192b19,
                accent: 0x548d42,
                light: 0x8bcf62,
                fog: 0x071109
            },

            hospital: {
                wall: 0x303b3d,
                floor: 0x465253,
                accent: 0x8bc5c5,
                light: 0xb5ffff,
                fog: 0x10191b
            },

            prison: {
                wall: 0x303030,
                floor: 0x242424,
                accent: 0x858585,
                light: 0xff5d50,
                fog: 0x100d0d
            },

            bunker: {
                wall: 0x30352d,
                floor: 0x292d26,
                accent: 0x9a8250,
                light: 0xffb66b,
                fog: 0x10130e
            }
        };
    }

    // CLEAR OLD ENVIRONMENT

    MysteryRoomEnvironments.prototype.clear = function () {

        if (!this.group) return;

        this.scene.remove(this.group);

        this.group.traverse(function (obj) {

            if (obj.geometry) {
                obj.geometry.dispose();
            }

            if (obj.material) {

                var materials = Array.isArray(obj.material)
                    ? obj.material
                    : [obj.material];

                materials.forEach(function (mat) {

                    if (mat.map) mat.map.dispose();
                    mat.dispose();

                });
            }
        });

        this.group = null;
        this.clues = [];
    };

    // ADD OBJECT TO ROOM

    MysteryRoomEnvironments.prototype.add = function (object) {

        this.group.add(object);
        return object;
    };

    // CREATE MATERIAL

    MysteryRoomEnvironments.prototype.material = function (
        color, roughness, metalness
    ) {

        return new this.THREE.MeshStandardMaterial({

            color: color,
            roughness: roughness === undefined ? 0.85 : roughness,
            metalness: metalness === undefined ? 0.05 : metalness

        });
    };

    // CREATE BOX

    MysteryRoomEnvironments.prototype.box = function (
        x, y, z, w, h, d, color
    ) {

        var T = this.THREE;

        var mesh = new T.Mesh(
            new T.BoxGeometry(w, h, d),
            this.material(color)
        );

        mesh.position.set(x, y, z);
        mesh.castShadow = true;
        mesh.receiveShadow = true;

        return this.add(mesh);
    };

    // CREATE CYLINDER

    MysteryRoomEnvironments.prototype.cylinder = function (
        x, y, z, radius, height, color
    ) {

        var T = this.THREE;

        var mesh = new T.Mesh(
            new T.CylinderGeometry(radius, radius, height, 16),
            this.material(color)
        );

        mesh.position.set(x, y, z);
        mesh.castShadow = true;

        return this.add(mesh);
    };

    // CREATE SPHERE

    MysteryRoomEnvironments.prototype.sphere = function (
        x, y, z, radius, color
    ) {

        var T = this.THREE;

        var mesh = new T.Mesh(
            new T.SphereGeometry(radius, 20, 16),
            this.material(color, 0.45, 0.1)
        );

        mesh.position.set(x, y, z);

        return this.add(mesh);
    };

    // CREATE ROOM LIGHT

    MysteryRoomEnvironments.prototype.light = function (
        color, intensity, x, y, z, distance
    ) {

        var T = this.THREE;

        var light = new T.PointLight(
            color,
            intensity,
            distance || 18
        );

        light.position.set(x, y, z);
        light.castShadow = true;

        return this.add(light);
    };

    // CREATE BASIC ROOM

    MysteryRoomEnvironments.prototype.createShell = function (theme) {

        var T = this.THREE;

        // FLOOR
        var floor = new T.Mesh(
            new T.PlaneGeometry(18, 20),
            this.material(theme.floor)
        );

        floor.rotation.x = -Math.PI / 2;
        floor.position.set(0, 0, -1);
        floor.receiveShadow = true;

        this.add(floor);

        // CEILING
        var ceiling = new T.Mesh(
            new T.PlaneGeometry(18, 20),
            this.material(0x111016)
        );

        ceiling.rotation.x = Math.PI / 2;
        ceiling.position.set(0, 5, -1);

        this.add(ceiling);

        // BACK WALL
        this.box(0, 2.5, -11, 18, 5, 0.3, theme.wall);

        // LEFT WALL
        this.box(-9, 2.5, -1, 0.3, 5, 20, theme.wall);

        // RIGHT WALL
        this.box(9, 2.5, -1, 0.3, 5, 20, theme.wall);

        // FRONT WALL - LEAVE OPEN FOR PLAYER VIEW
        this.box(-6.2, 2.5, 9, 5.6, 5, 0.3, theme.wall);
        this.box(6.2, 2.5, 9, 5.6, 5, 0.3, theme.wall);

        // WALL TRIMS
        this.box(0, 0.12, -10.75, 17.5, 0.18, 0.12, theme.accent);

        // LIGHTS
        var ambient = new T.AmbientLight(theme.light, 0.55);
        this.add(ambient);

        this.light(theme.light, 2.2, 0, 4, 0, 24);
    };

    // CREATE DOOR

    MysteryRoomEnvironments.prototype.createDoor = function (
        x, z, color
    ) {

        this.box(x, 1.5, z, 2.2, 3, 0.18, color);

        this.box(x, 1.5, z + 0.12, 0.12, 2.7, 0.08, 0x9b7847);

        this.sphere(x + 0.7, 1.4, z + 0.22, 0.09, 0xffd16a);
    };

    // CREATE WINDOW

    MysteryRoomEnvironments.prototype.createWindow = function (
        x, y, z, width, height, color
    ) {

        this.box(x, y, z, width, height, 0.12, color);

        this.box(
            x, y, z + 0.09,
            width - 0.15, height - 0.15,
            0.04, 0x172d40
        );

        this.box(x, y, z + 0.15, 0.06, height, 0xd0b88a);
        this.box(x, y, z + 0.15, width, 0.06, 0xd0b88a);
    };

    // CREATE INVESTIGATION CLUE

    MysteryRoomEnvironments.prototype.addClue = function (
        id, name, description, x, y, z, color, shape
    ) {

        var T = this.THREE;
        var geometry;

        if (shape === "sphere") {
            geometry = new T.SphereGeometry(0.22, 18, 14);
        } else if (shape === "cylinder") {
            geometry = new T.CylinderGeometry(0.18, 0.18, 0.3, 16);
        } else {
            geometry = new T.BoxGeometry(0.38, 0.28, 0.3);
        }

        var material = new T.MeshStandardMaterial({

            color: color || 0xffcc55,
            emissive: color || 0xffcc55,
            emissiveIntensity: 0.35,
            roughness: 0.5

        });

        var clue = new T.Mesh(geometry, material);

        clue.position.set(x, y, z);

        clue.userData = {

            isMysteryClue: true,
            clueId: id,
            clueName: name,
            description: description,
            inspected: false

        };

        clue.castShadow = true;

        this.add(clue);
        this.clues.push(clue);

        return clue;
    };


    // =====================================================
    // ROOM 1 - HAUNTED MANSION
    // =====================================================

    MysteryRoomEnvironments.prototype.createMansion = function () {

        var t = this.themes.mansion;

        // Fireplace
        this.box(-4, 1.5, -10.65, 3, 3, 0.3, 0x211314);
        this.box(-4, 0.3, -10.4, 2.5, 0.35, 0.5, 0x6c3020);

        // Sofa
        this.box(0, 0.55, -3, 3.5, 0.65, 1.1, 0x552b32);
        this.box(0, 1.1, -3.5, 3.5, 0.7, 0.3, 0x713a42);

        // Table
        this.box(3.5, 0.65, -5, 2.2, 0.18, 1.5, 0x69452b);
        this.box(2.7, 0.3, -5, 0.15, 0.6, 0.15, 0x30201a);
        this.box(4.3, 0.3, -5, 0.15, 0.6, 0.15, 0x30201a);

        // Chandeliers
        this.cylinder(0, 4, -4, 0.5, 0.2, 0xc29b55);
        this.light(0xff6644, 1.5, 0, 3.8, -4, 12);

        // Window and door
        this.createWindow(5, 2.7, -10.65, 2.5, 2.2, 0x76513b);
        this.createDoor(-6, 1.5, 8.75, 0x4c2929);

        // Clues
        this.addClue("mansion_key", "Old Key",
            "A rusty key found near the fireplace.",
            -3, 0.6, -9.8, 0xffcc55, "cylinder");

        this.addClue("mansion_letter", "Hidden Letter",
            "A suspicious letter left on the table.",
            3.5, 0.85, -5, 0xffe2a1);

        this.addClue("mansion_footprint", "Footprint",
            "A muddy footprint near the sofa.",
            1, 0.12, -2, 0x8c684b);
    };


    // =====================================================
    // ROOM 2 - ABANDONED MUSEUM
    // =====================================================

    MysteryRoomEnvironments.prototype.createMuseum = function () {

        // Display pedestals
        for (var x = -5; x <= 5; x += 5) {

            this.box(x, 0.55, -3, 1.5, 1.1, 1.5, 0x8c7348);
            this.box(x, 1.15, -3, 1.7, 0.12, 1.7, 0xc2a05a);

        }

        // Painting frames
        for (var px = -5; px <= 5; px += 5) {

            this.box(px, 2.8, -10.65, 2.1, 2.5, 0.2, 0x9b7842);
            this.box(px, 2.8, -10.5, 1.8, 2.2, 0.08, 0x182020);

        }

        // Exhibition counter
        this.box(0, 0.75, 2, 4, 1.5, 1, 0x59452c);

        // Display lights
        this.light(0xffd18a, 1.7, -5, 4, -3, 9);
        this.light(0xffd18a, 1.7, 5, 4, -3, 9);

        this.createDoor(-6, 1.5, 8.75, 0x8c7348);

        // Clues
        this.addClue("museum_glass", "Broken Glass",
            "Broken glass from the missing painting frame.",
            -5, 1.3, -3, 0x9deaff);

        this.addClue("museum_ticket", "Visitor Ticket",
            "An unusual visitor ticket with a handwritten note.",
            0, 1.6, 2, 0xffd66b);

        this.addClue("museum_fiber", "Fabric Fiber",
            "A small fabric fiber caught near the display.",
            5, 1.3, -3, 0xd6a4ff);
    };


    // =====================================================
    // ROOM 3 - MIDNIGHT TRAIN
    // =====================================================

    MysteryRoomEnvironments.prototype.createTrain = function () {

        // Train windows
        for (var x = -6; x <= 6; x += 4) {

            this.createWindow(
                x, 3, -10.65, 2.4, 1.6, 0x315b78
            );

        }

        // Passenger seats
        for (var z = -7; z <= 3; z += 5) {

            this.box(-5, 0.65, z, 2, 1.2, 1.8, 0x59414a);
            this.box(5, 0.65, z, 2, 1.2, 1.8, 0x59414a);

            this.box(-5, 1.25, z - 0.6, 2, 0.35, 0.35, 0x77535e);
            this.box(5, 1.25, z - 0.6, 2, 0.35, 0.35, 0x77535e);

        }

        // Luggage racks
        this.box(-5, 3.8, -4, 3, 0.15, 0.8, 0x89949b);
        this.box(5, 3.8, -4, 3, 0.15, 0.8, 0x89949b);

        // Train lights
        this.light(0x75baff, 1.5, 0, 4, -5, 12);
        this.light(0x75baff, 1.2, 0, 4, 3, 10);

        // Briefcase
        this.box(0, 0.35, -2, 1.2, 0.7, 0.8, 0x30251c);
        this.box(0, 0.75, -2, 0.5, 0.1, 0.12, 0xb39a62);

        // Clues
        this.addClue("train_ticket", "Train Ticket",
            "A ticket found beside an empty passenger seat.",
            -5, 1.4, -7, 0xffd16b);

        this.addClue("train_glove", "Lost Glove",
            "A glove with a strange mark.",
            5, 0.3, 3, 0xc5c5c5);

        this.addClue("train_briefcase", "Briefcase Mark",
            "A fingerprint mark on the briefcase.",
            0, 0.8, -2, 0x66ccff);
    };


    // =====================================================
    // ROOM 4 - CORPORATE OFFICE
    // =====================================================

    MysteryRoomEnvironments.prototype.createOffice = function () {

        // Executive desk
        this.box(0, 0.65, -3, 4, 0.2, 2, 0x63452e);
        this.box(-1.7, 0.3, -3, 0.15, 0.7, 0.15, 0x333333);
        this.box(1.7, 0.3, -3, 0.15, 0.7, 0.15, 0x333333);

        // Monitor
        this.box(0, 1.55, -3.6, 1.6, 1, 0.12, 0x101c29);

        // Office chair
        this.box(0, 0.8, -0.8, 1.2, 1.1, 0.8, 0x202a32);

        // Filing cabinets
        this.box(-6, 1.3, -7, 1.6, 2.6, 1.3, 0x4a5965);
        this.box(6, 1.3, -7, 1.6, 2.6, 1.3, 0x4a5965);

        // Office windows
        this.createWindow(0, 3, -10.65, 5, 2.5, 0x31556e);

        // Conference table
        this.box(0, 0.6, 3, 5, 0.2, 2, 0x514538);

        this.light(0x8bcfff, 1.5, 0, 4, -2, 15);

        this.createDoor(-6, 1.5, 8.75, 0x334654);

        // Clues
        this.addClue("office_document", "Secret Document",
            "A confidential proposal left on the desk.",
            0, 0.9, -3, 0xffe28a);

        this.addClue("office_usb", "USB Drive",
            "A USB drive hidden beside the monitor.",
            0.8, 1.3, -3.6, 0x39c5e6);

        this.addClue("office_card", "Access Card",
            "An employee access card found near the chair.",
            1, 0.3, -0.8, 0xff6655);
    };


    // =====================================================
    // ROOM 5 - UNDERGROUND LABORATORY
    // =====================================================

    MysteryRoomEnvironments.prototype.createLaboratory = function () {

        // Lab equipment
        for (var x = -5; x <= 5; x += 5) {

            this.cylinder(x, 1.2, -6, 0.55, 2.4, 0x367c75);

            this.cylinder(x, 2.5, -6, 0.62, 0.15, 0x8bded0);

            this.light(0x4bffe5, 0.9, x, 2, -6, 5);

        }

        // Research tables
        this.box(-4, 0.8, 0, 3, 0.2, 2, 0x48615e);
        this.box(4, 0.8, 0, 3, 0.2, 2, 0x48615e);

        // Control panel
        this.box(0, 2, -10.65, 5, 1.5, 0.2, 0x244a49);

        // Monitor screens
        this.box(-1.5, 2, -10.45, 0.9, 0.7, 0.08, 0x39d7c2);
        this.box(0, 2, -10.45, 0.9, 0.7, 0.08, 0x39d7c2);
        this.box(1.5, 2, -10.45, 0.9, 0.7, 0.08, 0x39d7c2);

        this.light(0x48ffe2, 1.8, 0, 4, 0, 15);

        this.createDoor(-6, 1.5, 8.75, 0x31534e);

        // Clues
        this.addClue("lab_sample", "Unknown Sample",
            "An unidentified chemical sample.",
            -5, 2.5, -6, 0x42ffe0, "cylinder");

        this.addClue("lab_report", "Research Report",
            "A missing experiment report.",
            -4, 0.95, 0, 0xffe28a);

        this.addClue("lab_chip", "Damaged Chip",
            "A damaged control-system chip.",
            4, 0.95, 0, 0x4dcfff);
    };


 
// ============================================================
// PART 3 — TEMPLE, FOREST, HOSPITAL, PRISON, BUNKER
// ============================================================

MysteryRoomEnvironments.prototype.createTemple = function () {
    const c = 0x493a2b;

    this.box(0, 0.5, -5, 5, 1, 3, 0x66513b);
    this.box(-5, 2, -7, 1, 4, 1, 0x8c6845);
    this.box(5, 2, -7, 1, 4, 1, 0x8c6845);
    this.box(0, 3.5, -7, 9, 0.5, 1, 0x9b754b);

    // Ancient pillars
    [-6, -2, 2, 6].forEach(x => {
        this.cylinder(x, 2, -4, 0.35, 4, 0x98734c);
        this.cylinder(x, 0.15, -4, 0.55, 0.3, 0x705238);
        this.cylinder(x, 4, -4, 0.55, 0.3, 0x705238);
    });

    // Central statue
    this.box(0, 0.6, -1, 2, 1.2, 2, 0x786044);
    this.sphere(0, 2.2, -1, 0.8, 0x9a805b);
    this.cylinder(0, 1.5, -1, 0.45, 1, 0x9a805b);

    // Oil lamps
    [-4, 4].forEach(x => {
        this.cylinder(x, 1, 2, 0.25, 1.5, 0x6a482d);
        this.light(0xffa34d, 1.1, x, 2, 2, 7);
    });

    this.createDoor(0, 8.75, 0x503421);

    this.addClue(
        "temple_symbol",
        "Ancient Symbol",
        "A strange symbol is carved into the temple pillar.",
        -6, 2.5, -4, 0xffcc66, "box"
    );

    this.addClue(
        "temple_scroll",
        "Ancient Scroll",
        "An old scroll contains a hidden message.",
        2, 1.5, -1, 0xffdd88, "box"
    );

    this.addClue(
        "temple_amulet",
        "Broken Amulet",
        "A broken amulet lies near the central statue.",
        0, 1.5, 1, 0xffaa33, "sphere"
    );
};


// ============================================================
// FOREST ROOM
// ============================================================

MysteryRoomEnvironments.prototype.createForest = function () {
    // Ground
    this.box(0, -0.2, 0, 18, 0.4, 20, 0x263b2a);

    // Trees
    const trees = [
        [-7, -6], [-5, -2], [-7, 4], [-4, 7],
        [7, -6], [5, -2], [7, 4], [4, 7],
        [-2, -9], [2, -9]
    ];

    trees.forEach(pos => {
        this.cylinder(pos[0], 2, pos[1], 0.35, 4, 0x503321);
        this.sphere(pos[0], 4.3, pos[1], 1.5, 0x183b27);
        this.sphere(pos[0] + 0.5, 4.8, pos[1], 1, 0x245333);
    });

    // Rocks
    this.sphere(-3, 0.5, -3, 0.8, 0x555b50);
    this.sphere(4, 0.4, 3, 0.7, 0x444b43);

    // Campfire
    this.cylinder(0, 0.25, 2, 0.7, 0.5, 0x4b3427);
    this.light(0xff7025, 2.5, 0, 1, 2, 10);

    // Wooden cabin
    this.box(0, 1.5, -8, 4, 3, 3, 0x513b2b);
    this.box(0, 3.3, -8, 4.5, 0.5, 3.5, 0x30251e);
    this.createDoor(0, -6.45, 0x302016);

    this.addClue(
        "forest_footprint",
        "Strange Footprint",
        "A fresh footprint is visible in the muddy ground.",
        -3, 0.25, 1, 0x9b805f, "box"
    );

    this.addClue(
        "forest_cloth",
        "Torn Cloth",
        "A piece of fabric is caught on a tree branch.",
        5, 3, -2, 0xaa3344, "box"
    );

    this.addClue(
        "forest_camp",
        "Camp Evidence",
        "Something unusual was left beside the campfire.",
        1, 0.7, 3, 0xffaa33, "sphere"
    );
};


// ============================================================
// HOSPITAL ROOM
// ============================================================

MysteryRoomEnvironments.prototype.createHospital = function () {
    // Hospital beds
    [-4, 4].forEach(x => {
        this.box(x, 0.8, -3, 3, 0.4, 4, 0xd9dfe3);
        this.box(x, 1.25, -4.2, 1.4, 0.5, 1, 0xffffff);
        this.box(x, 1.6, -3, 3.2, 0.15, 4.2, 0x9baab3);
    });

    // Medical cabinets
    this.box(-7, 1.5, -7, 1.5, 3, 1, 0x9fb9bd);
    this.box(7, 1.5, -7, 1.5, 3, 1, 0x9fb9bd);

    // Monitor
    this.box(0, 2, -7, 2.5, 1.5, 0x202c34);
    this.box(0, 2, -6.1, 2, 1, 0x245b55);

    // Reception table
    this.box(0, 0.7, 3, 5, 1.4, 1.5, 0x9ba7a9);

    // Ceiling lights
    this.light(0xb9e8ff, 1.8, 0, 4, 0, 15);
    this.light(0xffffff, 1, -5, 3.5, -4, 10);

    this.createDoor(0, 8.75, 0x42545a);

    this.addClue(
        "hospital_record",
        "Patient Record",
        "A patient record contains suspicious missing information.",
        0, 2, -6, 0x55ccff, "box"
    );

    this.addClue(
        "hospital_syringe",
        "Medical Evidence",
        "An unusual medical item was found near the bed.",
        4, 1.5, -2, 0xffcc55, "box"
    );

    this.addClue(
        "hospital_key",
        "Cabinet Key",
        "A small key is lying near the medical cabinet.",
        -7, 1.5, -6, 0xffdd66, "sphere"
    );
};


// ============================================================
// PRISON ROOM
// ============================================================

MysteryRoomEnvironments.prototype.createPrison = function () {
    // Prison cell
    this.box(0, 0.5, -5, 5, 1, 5, 0x55595b);

    // Vertical iron bars
    for (let x = -2; x <= 2; x += 0.5) {
        this.cylinder(x, 2, -2.5, 0.06, 4, 0x777f82);
    }

    // Horizontal bars
    [0.5, 1.5, 2.5, 3.5].forEach(y => {
        this.cylinder(0, y, -2.5, 0.05, 4.5, 0x626a6d);
        this.cylinder(0, y, -7.5, 0.05, 4.5, 0x626a6d);
    });

    // Bed
    this.box(-5, 0.6, -4, 3, 0.5, 4, 0x555d60);
    this.box(-5, 1, -5, 2.5, 0.3, 1.2, 0x9a9a8a);

    // Table
    this.box(5, 0.7, -3, 2.5, 1.4, 1.5, 0x51473c);

    // Wall light
    this.light(0xffd08a, 1.5, 0, 3.5, -9, 10);

    this.createDoor(0, 8.75, 0x343b3e);

    this.addClue(
        "prison_note",
        "Hidden Note",
        "A message is scratched into the prison wall.",
        -4, 2, -9, 0xffcc66, "box"
    );

    this.addClue(
        "prison_tool",
        "Metal Fragment",
        "A broken metal fragment is hidden near the bed.",
        -5, 1.2, -2, 0xbac5ca, "box"
    );

    this.addClue(
        "prison_mark",
        "Wall Mark",
        "A suspicious mark indicates a possible escape route.",
        4, 2, -9, 0xff5533, "sphere"
    );
};


// ============================================================
// SECRET BUNKER ROOM
// ============================================================

MysteryRoomEnvironments.prototype.createBunker = function () {
    // Main control desk
    this.box(0, 0.8, -4, 7, 1.6, 2, 0x303a42);

    // Control screens
    [-2, 0, 2].forEach(x => {
        this.box(x, 2, -2.9, 1.6, 1.2, 0x101c25);
        this.box(x, 2, -2.25, 1.3, 0.8, 0x14505b);
    });

    // Storage crates
    this.box(-6, 0.8, 2, 2, 1.6, 2, 0x4c5150);
    this.box(6, 0.8, 2, 2, 1.6, 2, 0x4c5150);

    // Pipes
    this.cylinder(-7, 3.5, -5, 0.15, 12, 0x69777b);
    this.cylinder(7, 3.5, -5, 0.15, 12, 0x69777b);

    // Warning lights
    this.light(0xff3333, 1.5, -5, 3.5, -5, 8);
    this.light(0x33bbff, 1.2, 5, 3.5, -5, 8);

    // Central server
    this.box(0, 1.5, 3, 2, 3, 2, 0x202b34);
    this.box(0, 2.5, 1.95, 1.5, 0.5, 0x123c50);

    this.createDoor(0, 8.75, 0x333b43);

    this.addClue(
        "bunker_drive",
        "Encrypted Drive",
        "A storage drive contains encrypted secret files.",
        0, 2, 3, 0x33ddff, "box"
    );

    this.addClue(
        "bunker_access",
        "Access Card",
        "A restricted access card was left near the control desk.",
        -2, 2, -2, 0xffcc33, "box"
    );

    this.addClue(
        "bunker_record",
        "Secret Recording",
        "A recording device contains evidence of a hidden operation.",
        6, 1.5, 2, 0xff5533, "sphere"
    );
};


// ============================================================
// LEVEL LOADER
// ============================================================

MysteryRoomEnvironments.prototype.setLevel = function (levelId) {
    this.clear();

    this.currentLevel = levelId;
    this.group = new this.THREE.Group();
    this.scene.add(this.group);

    const theme = this.themes[levelId] || this.themes.mansion;

    if (this.scene.background && this.scene.background.isColor) {
        this.scene.background.set(theme.fog);
    } else {
        this.scene.background = new this.THREE.Color(theme.fog);
    }

    this.createShell(theme);

    const levelMethods = {
        mansion: this.createMansion,
        museum: this.createMuseum,
        train: this.createTrain,
        office: this.createOffice,
        laboratory: this.createLaboratory,
        temple: this.createTemple,
        forest: this.createForest,
        hospital: this.createHospital,
        prison: this.createPrison,
        bunker: this.createBunker
    };

    const createRoom = levelMethods[levelId] || this.createMansion;
    createRoom.call(this);

    return this.group;
};


// ============================================================
// CLUE INSPECTION — CLICK OR TAP
// ============================================================

MysteryRoomEnvironments.prototype.inspectAt = function (
    clientX,
    clientY,
    callback
) {
    if (!this.renderer || !this.renderer.domElement) return null;
    if (!this.camera || !this.clues.length) return null;

    const rect = this.renderer.domElement.getBoundingClientRect();

    this.pointer.x = ((clientX - rect.left) / rect.width) * 2 - 1;
    this.pointer.y = -((clientY - rect.top) / rect.height) * 2 + 1;

    this.raycaster.setFromCamera(this.pointer, this.camera);

    const hits = this.raycaster.intersectObjects(this.clues, false);

    if (!hits.length) return null;

    const clue = hits[0].object;
    clue.userData.inspected = true;

    if (typeof callback === "function") {
        callback(clue.userData);
    }

    return clue.userData;
};


// ============================================================
// GET CLUES / CURRENT LEVEL
// ============================================================

MysteryRoomEnvironments.prototype.getClues = function () {
    return this.clues.map(clue => clue.userData);
};

MysteryRoomEnvironments.prototype.getCurrentLevel = function () {
    return this.currentLevel;
};

MysteryRoomEnvironments.prototype.destroy = function () {
    this.clear();
};


// ============================================================
// EXPORT
// ============================================================

window.MysteryRoomEnvironments = MysteryRoomEnvironments;

})(window);

  
