
(function (global) {
  "use strict";

  // =========================================
  // MYSTERYVERSE 3D ENVIRONMENT ENGINE
  // =========================================

  function MysteryEnvironmentSystem(scene, THREE) {
    this.scene = scene;
    this.THREE = THREE;
    this.group = null;
    this.currentLevel = "";
    this.interactables = [];
    this.materials = {};
    this.initializeMaterials();
  }

  // =========================================
  // MATERIALS
  // =========================================

  MysteryEnvironmentSystem.prototype.initializeMaterials = function () {
    const T = this.THREE;

    function mat(color, roughness, metalness) {
      return new T.MeshStandardMaterial({
        color: color,
        roughness: roughness === undefined ? 0.8 : roughness,
        metalness: metalness || 0
      });
    }

    this.materials = {
      wall: mat(0xaaa08c),
      darkWall: mat(0x292522),
      wood: mat(0x70452b),
      darkWood: mat(0x302019),
      floor: mat(0x59402e),
      marble: mat(0xb9b3a8, 0.35),
      gold: mat(0xb58a43, 0.3, 0.7),
      metal: mat(0x59636b, 0.35, 0.75),
      black: mat(0x111417, 0.4),
      glass: new T.MeshPhysicalMaterial({
        color: 0x9dcbd8,
        transparent: true,
        opacity: 0.24,
        roughness: 0.15,
        metalness: 0.1,
        depthWrite: false
      }),
      red: mat(0x761e19),
      green: mat(0x28543b),
      cream: mat(0xd8c7a6),
      stone: mat(0x77736b),
      white: mat(0xe5e1d8),
      blue: mat(0x243e59)
    };
  };

  // =========================================
  // CLEAN OLD ROOM
  // =========================================

  MysteryEnvironmentSystem.prototype.clear = function () {
    if (!this.group) return;

    this.scene.remove(this.group);

    this.group.traverse(function (obj) {
      if (obj.geometry) obj.geometry.dispose();
    });

    this.group = null;
    this.interactables = [];
  };

  // =========================================
  // BASIC BUILDERS
  // =========================================

  MysteryEnvironmentSystem.prototype.startRoom = function () {
    this.group = new this.THREE.Group();
    this.scene.add(this.group);
  };

  MysteryEnvironmentSystem.prototype.box = function (
    x, y, z, sx, sy, sz, material
  ) {
    const T = this.THREE;

    const mesh = new T.Mesh(
      new T.BoxGeometry(sx, sy, sz),
      material
    );

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    this.group.add(mesh);
    return mesh;
  };

  MysteryEnvironmentSystem.prototype.cylinder = function (
    x, y, z, rt, rb, h, material
  ) {
    const T = this.THREE;

    const mesh = new T.Mesh(
      new T.CylinderGeometry(rt, rb, h, 16),
      material
    );

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    this.group.add(mesh);
    return mesh;
  };

  MysteryEnvironmentSystem.prototype.sphere = function (
    x, y, z, radius, material
  ) {
    const T = this.THREE;

    const mesh = new T.Mesh(
      new T.SphereGeometry(radius, 16, 12),
      material
    );

    mesh.position.set(x, y, z);
    this.group.add(mesh);
    return mesh;
  };

  // =========================================
  // ROOM LIGHTING
  // =========================================

  MysteryEnvironmentSystem.prototype.lighting = function (
    ambientColor, pointColor, power
  ) {
    const T = this.THREE;

    const ambient = new T.AmbientLight(
      ambientColor || 0xc0b5a0,
      1.15
    );

    this.group.add(ambient);

    const main = new T.DirectionalLight(0xffd4a0, 1.7);
    main.position.set(-5, 9, 6);
    main.castShadow = true;
    main.shadow.mapSize.set(512, 512);
    main.shadow.camera.left = -12;
    main.shadow.camera.right = 12;
    main.shadow.camera.top = 12;
    main.shadow.camera.bottom = -12;
    this.group.add(main);

    const lamp = new T.PointLight(
      pointColor || 0xffad62,
      power || 1.8,
      22
    );

    lamp.position.set(0, 3.4, -2);
    this.group.add(lamp);
  };

  // =========================================
  // INTERACTIVE OBJECT REGISTRATION
  // =========================================

  MysteryEnvironmentSystem.prototype.addClue = function (
    mesh, clueName, clueDescription
  ) {
    mesh.userData.mysteryClue = true;
    mesh.userData.clueName = clueName;
    mesh.userData.clueDescription = clueDescription;

    this.interactables.push(mesh);
    return mesh;
  };

  // =========================================
  // COMMON ROOM SHELL
  // =========================================

  MysteryEnvironmentSystem.prototype.roomShell = function (
    wallMaterial, floorMaterial, ceilingMaterial
  ) {
    this.box(
      0, -0.2, 0, 14, 0.4, 14,
      floorMaterial || this.materials.floor
    );

    this.box(
      -7, 2.5, 0, 0.3, 5, 14,
      wallMaterial || this.materials.wall
    );

    this.box(
      7, 2.5, 0, 0.3, 5, 14,
      wallMaterial || this.materials.wall
    );

    this.box(
      0, 2.5, -7, 14, 5, 0.3,
      wallMaterial || this.materials.wall
    );

    this.box(
      0, 5.1, 0, 14, 0.2, 14,
      ceilingMaterial || this.materials.darkWood
    );
  };

  // =========================================
  // FURNITURE HELPERS
  // =========================================

  MysteryEnvironmentSystem.prototype.table = function (
    x, z, width, depth, height, material
  ) {
    const m = material || this.materials.wood;

    this.box(
      x, height, z,
      width, 0.18, depth, m
    );

    const legX = width / 2 - 0.12;
    const legZ = depth / 2 - 0.12;

    this.box(x - legX, height / 2, z - legZ, 0.16, height, 0.16, m);
    this.box(x + legX, height / 2, z - legZ, 0.16, height, 0.16, m);
    this.box(x - legX, height / 2, z + legZ, 0.16, height, 0.16, m);
    this.box(x + legX, height / 2, z + legZ, 0.16, height, 0.16, m);
  };

  MysteryEnvironmentSystem.prototype.chair = function (
    x, z, material
  ) {
    const m = material || this.materials.darkWood;

    this.box(x, 0.65, z, 0.9, 0.16, 0.85, m);
    this.box(x, 1.2, z - 0.34, 0.9, 1.1, 0.14, m);

    this.box(x - 0.34, 0.32, z - 0.3, 0.12, 0.65, 0.12, m);
    this.box(x + 0.34, 0.32, z - 0.3, 0.12, 0.65, 0.12, m);
    this.box(x - 0.34, 0.32, z + 0.3, 0.12, 0.65, 0.12, m);
    this.box(x + 0.34, 0.32, z + 0.3, 0.12, 0.65, 0.12, m);
  };

  // =========================================
  // ROOM 01: ABANDONED MANSION
  // =========================================

  MysteryEnvironmentSystem.prototype.createMansion = function () {
    this.startRoom();

    this.roomShell(
      this.materials.darkWall,
      this.materials.wood,
      this.materials.darkWood
    );

    this.lighting(0x8b7968, 0xffa34d, 2.2);

    // Fireplace

    this.box(-3.8, 1.5, -6.55, 3.2, 2.8, 0.55, this.materials.stone);
    this.box(-3.8, 0.85, -6.15, 1.5, 1.2, 0.3, this.materials.black);
    this.box(-3.8, 2.95, -6.1, 3.6, 0.22, 0.7, this.materials.wood);

    // Fireplace flame decoration

    const fire = this.sphere(
      -3.8, 0.8, -5.95, 0.32, this.materials.red
    );

    fire.scale.set(1, 1.5, 0.6);

    // Antique clock

    this.box(4.8, 2.1, -6.55, 1.2, 3.9, 0.55, this.materials.darkWood);
    this.cylinder(4.8, 3.1, -6.18, 0.42, 0.42, 0.08, this.materials.gold);

    // Mansion dining table

    this.table(
      0, -1.2, 4.2, 1.7, 1.4,
      this.materials.darkWood
    );

    this.chair(-2.1, -1.2, this.materials.wood);
    this.chair(2.1, -1.2, this.materials.wood);
    this.chair(0, 0.1, this.materials.wood);

    // Chandelier

    this.cylinder(
      0, 4.45, 0, 0.12, 0.12, 0.7,
      this.materials.gold
    );

    for (let i = 0; i < 5; i++) {
      const angle = (Math.PI * 2 * i) / 5;
      const x = Math.cos(angle) * 1.2;
      const z = Math.sin(angle) * 1.2;

      this.cylinder(
        x, 4.05, z, 0.07, 0.07, 0.7,
        this.materials.gold
      );

      this.sphere(
        x, 3.7, z, 0.15, this.materials.cream
      );
    }

    // Rug

    this.box(
      0, 0.025, 0, 5.2, 0.05, 3.8,
      this.materials.red
    );

    // Side cabinet

    this.box(
      -5.4, 1.1, 1.8, 1.4, 2.2, 1.2,
      this.materials.darkWood
    );

    this.box(
      -5.4, 1.1, 1.17, 1.1, 0.12, 0.08,
      this.materials.gold
    );

    // Painting frame

    this.box(
      2.8, 3.2, -6.55, 2.1, 1.8, 0.18,
      this.materials.gold
    );

    this.box(
      2.8, 3.2, -6.43, 1.8, 1.5, 0.08,
      this.materials.red
    );

    // Mansion clue objects

    const diary = this.box(
      -5.2, 2.3, 1.8, 0.55, 0.08, 0.7,
      this.materials.green
    );

    this.addClue(
      diary,
      "Antique Diary",
      "A dusty diary with a hidden handwritten message."
    );

    const clockClue = this.box(
      4.8, 2.1, -6.05, 0.18, 0.18, 0.12,
      this.materials.gold
    );

    this.addClue(
      clockClue,
      "Broken Clock",
      "The clock stopped at a suspicious time."
    );

    const carpetClue = this.box(
      0, 0.08, 1.2, 0.5, 0.04, 0.5,
      this.materials.metal
    );

    this.addClue(
      carpetClue,
      "Hidden Floor Object",
      "Something metallic is hidden near the carpet."
    );

    this.currentLevel = "mansion";
  };

  // =========================================
  // ROOM 02: FORGOTTEN MUSEUM
  // =========================================

  MysteryEnvironmentSystem.prototype.createMuseum = function () {
    this.startRoom();

    this.roomShell(
      this.materials.cream,
      this.materials.marble,
      this.materials.white
    );

    this.lighting(0xd6d1c5, 0xffd99b, 1.8);

    // Central display platform

    this.cylinder(
      0, 0.25, 0, 2.1, 2.1, 0.5,
      this.materials.white
    );

    this.cylinder(
      0, 1.3, 0, 0.9, 0.9, 1.6,
      this.materials.gold
    );

    // Glass display cover

    const display = this.box(
      0, 2.45, 0, 2.1, 2.1, 2.1,
      this.materials.glass
    );

    // Museum statue

    this.cylinder(
      -4.5, 0.55, -3.8, 0.8, 1, 1.1,
      this.materials.stone
    );

    this.sphere(
      -4.5, 1.8, -3.8, 0.55,
      this.materials.white
    );

    this.box(
      -4.5, 2.5, -3.8, 0.25, 1.2, 0.25,
      this.materials.white
    );

    // Painting gallery

    for (let i = 0; i < 3; i++) {
      const x = -4 + i * 4;

      this.box(
        x, 3.1, -6.55, 2.2, 1.9, 0.15,
        this.materials.gold
      );

      this.box(
        x, 3.1, -6.42, 1.9, 1.6, 0.08,
        i === 1 ? this.materials.blue : this.materials.red
      );
    }

    // Security desk

    this.table(
      4.8, 3.8, 2.6, 1.2, 1.1,
      this.materials.darkWood
    );

    // Security monitor

    this.box(
      4.8, 2.05, 3.35, 1.2, 0.8, 0.15,
      this.materials.black
    );

    this.box(
      4.8, 1.55, 3.35, 0.16, 0.3, 0.16,
      this.materials.metal
    );

    // Display lights

    for (let i = 0; i < 4; i++) {
      const x = -4.5 + i * 3;

      const spotlight = new this.THREE.SpotLight(
        0xffe6b0,
        2.2,
        12,
        Math.PI / 5,
        0.4
      );

      spotlight.position.set(x, 4.7, 1);
      spotlight.target.position.set(x, 0, 0);

      this.group.add(spotlight);
      this.group.add(spotlight.target);
    }

    // Museum evidence

    const footprint = this.box(
      2.5, 0.06, 3.1, 0.65, 0.05, 0.35,
      this.materials.darkWood
    );

    this.addClue(
      footprint,
      "Strange Footprint",
      "A muddy footprint near the missing artifact display."
    );

    const sensor = this.box(
      -5.8, 3.8, -6.15, 0.45, 0.2, 0.3,
      this.materials.red
    );

    this.addClue(
      sensor,
      "Security Sensor",
      "The security sensor shows an unusual interruption."
    );

    const windowClue = this.box(
      6.82, 2.8, 1.2, 0.08, 1.8, 2.2,
      this.materials.glass
    );

    this.addClue(
      windowClue,
      "Museum Window",
      "A small mark is visible on the window frame."
    );

    this.addClue(
      display,
      "Empty Artifact Display",
      "The artifact is missing. Inspect the glass cover carefully."
    );

    this.currentLevel = "museum";
  };

  // =========================================
  //  ADD ROOMS 03, 04 AND 05
  // =========================================

  // =========================================
  // ROOM 03: MIDNIGHT TRAIN
  // =========================================

  MysteryEnvironmentSystem.prototype.createTrain = function () {
    this.startRoom();

    const T = this.THREE;

    // Long railway carriage

    this.box(0, -0.2, 0, 8, 0.4, 18, this.materials.darkWood);
    this.box(-4, 2.2, 0, 0.25, 4.4, 18, this.materials.blue);
    this.box(4, 2.2, 0, 0.25, 4.4, 18, this.materials.blue);
    this.box(0, 4.5, 0, 8, 0.2, 18, this.materials.darkWood);

    this.lighting(0x7d8794, 0xffd18a, 1.5);

    // Railway windows

    for (let i = -2; i <= 2; i++) {
      const z = i * 3;

      this.box(
        -3.85, 2.8, z,
        0.12, 1.6, 1.9,
        this.materials.glass
      );

      this.box(
        3.85, 2.8, z,
        0.12, 1.6, 1.9,
        this.materials.glass
      );

      this.box(
        -3.72, 3.65, z,
        0.18, 0.12, 2.1,
        this.materials.gold
      );

      this.box(
        3.72, 3.65, z,
        0.18, 0.12, 2.1,
        this.materials.gold
      );
    }

    // Passenger seats

    for (let i = -2; i <= 2; i++) {
      const z = i * 3;

      this.box(
        -2.6, 0.7, z,
        1.4, 0.5, 1.5,
        this.materials.red
      );

      this.box(
        -2.6, 1.45, z - 0.55,
        1.4, 1.1, 0.25,
        this.materials.red
      );

      this.box(
        2.6, 0.7, z,
        1.4, 0.5, 1.5,
        this.materials.green
      );

      this.box(
        2.6, 1.45, z - 0.55,
        1.4, 1.1, 0.25,
        this.materials.green
      );
    }

    // Luggage racks

    this.box(
      -2.5, 3.8, 0,
      1.8, 0.12, 16,
      this.materials.metal
    );

    this.box(
      2.5, 3.8, 0,
      1.8, 0.12, 16,
      this.materials.metal
    );

    // Luggage bags

    this.box(
      -2.5, 4.15, -4,
      1.1, 0.65, 0.8,
      this.materials.darkWood
    );

    this.box(
      2.5, 4.15, 4,
      0.9, 0.65, 1.1,
      this.materials.wood
    );

    // Compartment doors

    this.box(
      0, 2.1, -8.85,
      3.5, 4.2, 0.18,
      this.materials.darkWood
    );

    this.box(
      0, 2.1, 8.85,
      3.5, 4.2, 0.18,
      this.materials.darkWood
    );

    // Ceiling lamps

    for (let i = -2; i <= 2; i++) {
      const lamp = new T.PointLight(0xffd49a, 1.1, 8);
      lamp.position.set(0, 4.1, i * 3);
      this.group.add(lamp);

      this.box(
        0, 4.35, i * 3,
        1.1, 0.08, 0.5,
        this.materials.cream
      );
    }

    // Investigation clues

    const ticket = this.box(
      -2.6, 1.0, -3,
      0.45, 0.05, 0.65,
      this.materials.cream
    );

    this.addClue(
      ticket,
      "Passenger Ticket",
      "A ticket with a suspiciously altered passenger name."
    );

    const briefcase = this.box(
      2.6, 1.05, 3,
      0.9, 0.7, 0.35,
      this.materials.darkWood
    );

    this.addClue(
      briefcase,
      "Passenger Briefcase",
      "The briefcase contains signs of forced opening."
    );

    const windowMark = this.box(
      -3.75, 2.4, 0,
      0.06, 0.25, 0.4,
      this.materials.red
    );

    this.addClue(
      windowMark,
      "Window Mark",
      "An unusual scratch appears beside the train window."
    );

    this.currentLevel = "train";
  };


  // =========================================
  // ROOM 04: GLASS TOWER OFFICE
  // =========================================

  MysteryEnvironmentSystem.prototype.createOffice = function () {
    this.startRoom();

    this.roomShell(
      this.materials.blue,
      this.materials.marble,
      this.materials.white
    );

    this.lighting(0xb7c7d8, 0x9dd9ff, 1.7);

    // Glass office partitions

    this.box(
      -3, 2.1, -2,
      0.12, 4.2, 7,
      this.materials.glass
    );

    this.box(
      3, 2.1, -2,
      0.12, 4.2, 7,
      this.materials.glass
    );

    this.box(
      0, 2.1, 1.5,
      6, 4.2, 0.12,
      this.materials.glass
    );

    // Executive desk

    this.table(
      0, -3.2, 4.5, 2, 1.35,
      this.materials.darkWood
    );

    // Executive chair

    this.chair(0, -4.5, this.materials.black);

    // Computer monitor

    this.box(
      0, 2.25, -2.4,
      1.8, 1.1, 0.16,
      this.materials.black
    );

    this.box(
      0, 1.65, -2.4,
      0.2, 0.45, 0.2,
      this.materials.metal
    );

    // Keyboard

    this.box(
      0, 1.52, -1.4,
      1.3, 0.08, 0.45,
      this.materials.black
    );

    // Conference table

    this.table(
      0, 2.8, 4.8, 1.6, 1.1,
      this.materials.wood
    );

    this.chair(-2.7, 2.8, this.materials.black);
    this.chair(2.7, 2.8, this.materials.black);

    // File cabinets

    for (let i = 0; i < 3; i++) {
      const z = -4 + i * 1.5;

      this.box(
        -5.8, 1.2, z,
        1.2, 2.4, 1.2,
        this.materials.metal
      );

      this.box(
        -5.15, 1.2, z,
        0.08, 0.12, 0.25,
        this.materials.gold
      );
    }

    // CCTV camera

    this.box(
      5.9, 4.2, -5.8,
      0.6, 0.3, 0.45,
      this.materials.black
    );

    this.cylinder(
      5.9, 4.0, -5.8,
      0.13, 0.13, 0.35,
      this.materials.metal
    );

    // Window wall

    this.box(
      0, 2.6, 6.8,
      12, 4.8, 0.15,
      this.materials.glass
    );

    // Office lights

    for (let i = -1; i <= 1; i++) {
      const light = new T.PointLight(0xb9ddff, 1.0, 9);
      light.position.set(i * 3, 4.3, 0);
      this.group.add(light);
    }

    // Investigation clues

    const document = this.box(
      0.7, 1.55, -3.2,
      0.75, 0.05, 0.9,
      this.materials.cream
    );

    this.addClue(
      document,
      "Confidential Proposal",
      "A confidential business proposal with a missing signature."
    );

    const usb = this.box(
      -1.0, 1.58, -2.5,
      0.35, 0.09, 0.15,
      this.materials.gold
    );

    this.addClue(
      usb,
      "Unknown USB Drive",
      "An unregistered USB drive found near the executive computer."
    );

    const cameraClue = this.box(
      5.55, 4.15, -5.8,
      0.15, 0.15, 0.15,
      this.materials.red
    );

    this.addClue(
      cameraClue,
      "CCTV Indicator",
      "The CCTV indicator suggests a possible recording interruption."
    );

    this.currentLevel = "office";
  };


  // =========================================
  // ROOM 05: HIDDEN LABORATORY
  // =========================================

  MysteryEnvironmentSystem.prototype.createLaboratory = function () {
    this.startRoom();

    this.roomShell(
      this.materials.blue,
      this.materials.tile,
      this.materials.darkWall
    );

    this.lighting(0x8ca8b7, 0x55dfff, 2.0);

    // Lab work benches

    this.table(
      -3.5, -2.5, 3.8, 1.3, 1.2,
      this.materials.metal
    );

    this.table(
      3.5, -2.5, 3.8, 1.3, 1.2,
      this.materials.metal
    );

    // Laboratory cabinets

    for (let i = 0; i < 4; i++) {
      const x = -5.5 + i * 3.6;

      this.box(
        x, 2.0, -6.5,
        1.2, 3.8, 0.4,
        this.materials.white
      );

      this.box(
        x, 2.0, -6.25,
        0.9, 3.2, 0.08,
        this.materials.glass
      );
    }

    // Test tubes

    for (let i = 0; i < 5; i++) {
      const x = -4.6 + i * 0.5;

      this.cylinder(
        x, 2.0, -2.5,
        0.09, 0.09, 0.65,
        this.materials.glass
      );

      this.cylinder(
        x, 1.8, -2.5,
        0.08, 0.08, 0.2,
        this.materials.green
      );
    }

    // Main control panel

    this.box(
      0, 2.2, -6.5,
      3.5, 2.5, 0.5,
      this.materials.black
    );

    // Control screen

    this.box(
      0, 2.5, -6.2,
      2.6, 1.2, 0.08,
      this.materials.blue
    );

    // Warning indicators

    for (let i = 0; i < 3; i++) {
      const color =
        i === 0 ? this.materials.red :
        i === 1 ? this.materials.green :
        this.materials.gold;

      this.sphere(
        -0.6 + i * 0.6,
        1.5,
        -6.15,
        0.12,
        color
      );
    }

    // Glass experiment chamber

    this.box(
      4.8, 2.0, 2.0,
      2.2, 3.8, 2.2,
      this.materials.glass
    );

    this.box(
      4.8, 0.15, 2.0,
      2.6, 0.3, 2.6,
      this.materials.metal
    );

    // Ceiling pipes

    for (let i = 0; i < 3; i++) {
      this.cylinder(
        -3 + i * 3, 4.5, 0,
        0.08, 0.08, 12,
        this.materials.metal
      ).rotation.x = Math.PI / 2;
    }

    // Lab lighting panels

    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3, 4.8, 1,
        1.8, 0.08, 0.8,
        this.materials.cream
      );

      const light = new T.PointLight(0x8ceaff, 1.4, 10);
      light.position.set(i * 3, 4.1, 1);
      this.group.add(light);
    }

    // Evidence

    const sample = this.cylinder(
      -3.5, 1.95, -2.5,
      0.12, 0.12, 0.5,
      this.materials.red
    );

    this.addClue(
      sample,
      "Unknown Chemical Sample",
      "A sealed sample has an unusual color and label."
    );

    const accessCard = this.box(
      0.7, 1.55, -6.0,
      0.5, 0.06, 0.3,
      this.materials.gold
    );

    this.addClue(
      accessCard,
      "Restricted Access Card",
      "An access card was left beside the laboratory control panel."
    );

    const chamberClue = this.box(
      4.8, 2.1, 0.85,
      0.5, 0.5, 0.08,
      this.materials.red
    );

    this.addClue(
      chamberClue,
      "Experiment Chamber",
      "The chamber shows evidence of an unauthorized experiment."
    );

    this.currentLevel = "laboratory";
  };

  // =========================================
  // ADD ROOM
  // =========================================

  // =========================================
  // ROOM 06: ABANDONED HOSPITAL
  // =========================================

  MysteryEnvironmentSystem.prototype.createHospital = function () {
    this.startRoom();

    this.roomShell(
      this.materials.white,
      this.materials.tile,
      this.materials.white
    );

    this.lighting(0xc5d4d9, 0xb8e5ff, 1.5);

    // Hospital beds

    for (let i = 0; i < 3; i++) {
      const z = -4 + i * 4;

      this.box(
        -4.2, 0.65, z,
        2.5, 0.25, 1.5,
        this.materials.white
      );

      this.box(
        -5.1, 1.1, z,
        0.2, 1.1, 1.5,
        this.materials.metal
      );

      this.box(
        -4.2, 0.85, z,
        2.0, 0.25, 1.25,
        this.materials.cream
      );

      // Pillow

      this.box(
        -5.0, 1.05, z,
        0.65, 0.25, 0.85,
        this.materials.white
      );

      // Bed legs

      this.box(
        -5.2, 0.3, z - 0.6,
        0.12, 0.6, 0.12,
        this.materials.metal
      );

      this.box(
        -3.2, 0.3, z + 0.6,
        0.12, 0.6, 0.12,
        this.materials.metal
      );
    }

    // Medical trolley

    this.table(
      2.8, -2.5, 1.8, 1.0, 0.9,
      this.materials.metal
    );

    this.cylinder(
      2.1, 0.12, -2.9,
      0.13, 0.13, 0.2,
      this.materials.black
    );

    this.cylinder(
      3.5, 0.12, -2.9,
      0.13, 0.13, 0.2,
      this.materials.black
    );

    // Medicine cabinets

    this.box(
      5.7, 2.0, -4.8,
      1.5, 3.8, 1.0,
      this.materials.white
    );

    this.box(
      5.7, 2.0, -4.25,
      1.2, 3.2, 0.08,
      this.materials.glass
    );

    // Operation lamp

    this.cylinder(
      0, 4.6, 2,
      0.1, 0.1, 0.7,
      this.materials.metal
    );

    this.sphere(
      0, 4.1, 2,
      0.65,
      this.materials.white
    );

    // IV stand

    this.cylinder(
      -1.2, 1.7, 3.4,
      0.04, 0.04, 2.8,
      this.materials.metal
    );

    this.box(
      -1.2, 3.0, 3.4,
      0.6, 0.75, 0.12,
      this.materials.glass
    );

    // Hospital monitor

    this.box(
      3.8, 2.3, 3.0,
      1.4, 1.1, 0.2,
      this.materials.black
    );

    this.box(
      3.8, 2.3, 2.88,
      1.1, 0.7, 0.04,
      this.materials.green
    );

    // Emergency light

    this.box(
      0, 4.4, -6.65,
      1.6, 0.35, 0.18,
      this.materials.red
    );

    // Evidence

    const medicalFile = this.box(
      5.7, 3.1, -4.1,
      0.65, 0.08, 0.7,
      this.materials.blue
    );

    this.addClue(
      medicalFile,
      "Patient Medical File",
      "A patient file contains an unexplained alteration."
    );

    const syringe = this.cylinder(
      2.8, 1.05, -2.5,
      0.06, 0.06, 0.65,
      this.materials.glass
    );

    syringe.rotation.z = Math.PI / 2;

    this.addClue(
      syringe,
      "Unusual Syringe",
      "A syringe was found away from the medical supplies."
    );

    const monitorClue = this.box(
      3.8, 2.3, 2.72,
      0.18, 0.18, 0.08,
      this.materials.red
    );

    this.addClue(
      monitorClue,
      "Monitor Warning",
      "The monitor contains a record of an unusual interruption."
    );

    this.currentLevel = "hospital";
  };


  // =========================================
  // ROOM 07: POLICE INVESTIGATION HQ
  // =========================================

  MysteryEnvironmentSystem.prototype.createPoliceStation = function () {
    this.startRoom();

    this.roomShell(
      this.materials.darkWall,
      this.materials.wood,
      this.materials.darkWood
    );

    this.lighting(0x9299a2, 0xffc47c, 1.8);

    // Main detective desk

    this.table(
      0, -2.8, 3.5, 1.8, 1.3,
      this.materials.darkWood
    );

    this.chair(0, -4.1, this.materials.black);

    // Investigation evidence board

    this.box(
      0, 3.0, -6.55,
      5.8, 2.6, 0.18,
      this.materials.wood
    );

    this.box(
      0, 3.0, -6.4,
      5.4, 2.2, 0.06,
      this.materials.cream
    );

    // Evidence photographs

    for (let i = 0; i < 4; i++) {
      const x = -1.9 + i * 1.25;

      this.box(
        x, 3.3, -6.25,
        0.8, 0.75, 0.05,
        i % 2 === 0 ? this.materials.red : this.materials.blue
      );
    }

    // Connecting evidence strings

    for (let i = 0; i < 3; i++) {
      const line = this.box(
        -0.6 + i * 1.1,
        2.7,
        -6.2,
        1.1, 0.025, 0.025,
        this.materials.red
      );

      line.rotation.z = i % 2 === 0 ? 0.3 : -0.3;
    }

    // Filing cabinets

    for (let i = 0; i < 3; i++) {
      const z = -3 + i * 2;

      this.box(
        -5.7, 1.5, z,
        1.3, 3, 1.2,
        this.materials.metal
      );

      for (let j = 0; j < 3; j++) {
        this.box(
          -5.0, 0.65 + j * 0.85, z,
          0.08, 0.08, 0.35,
          this.materials.gold
        );
      }
    }

    // Interrogation table

    this.table(
      3.8, 2.4, 2.8, 1.4, 1.1,
      this.materials.wood
    );

    this.chair(3.8, 0.8, this.materials.black);
    this.chair(3.8, 4.0, this.materials.black);

    // Interrogation lamp

    this.cylinder(
      3.8, 2.0, 2.4,
      0.06, 0.06, 0.8,
      this.materials.metal
    );

    this.sphere(
      3.8, 2.4, 2.4,
      0.2,
      this.materials.cream
    );

    // Desk computer

    this.box(
      -0.4, 2.0, -2.9,
      1.3, 0.9, 0.15,
      this.materials.black
    );

    this.box(
      -0.4, 1.5, -2.9,
      0.2, 0.4, 0.2,
      this.materials.metal
    );

    // Police shield decoration

    this.cylinder(
      5.8, 3.2, -6.4,
      0.65, 0.65, 0.12,
      this.materials.gold
    );

    // Evidence clues

    const fingerprint = this.box(
      -0.4, 1.55, -2.1,
      0.5, 0.04, 0.6,
      this.materials.cream
    );

    this.addClue(
      fingerprint,
      "Fingerprint Report",
      "A fingerprint report contains an unidentified print."
    );

    const caseFile = this.box(
      0.9, 1.55, -2.6,
      0.7, 0.06, 0.9,
      this.materials.red
    );

    this.addClue(
      caseFile,
      "Confidential Case File",
      "A restricted police file has a missing page."
    );

    const recorder = this.box(
      3.8, 1.55, 2.4,
      0.55, 0.15, 0.3,
      this.materials.black
    );

    this.addClue(
      recorder,
      "Audio Recorder",
      "An audio recorder contains a suspicious fragment."
    );

    this.currentLevel = "police";
  };


  // =========================================
  // ROOM 08: MYSTERY YACHT
  // =========================================

  MysteryEnvironmentSystem.prototype.createYacht = function () {
    this.startRoom();

    // Yacht cabin architecture

    this.roomShell(
      this.materials.wood,
      this.materials.darkWood,
      this.materials.blue
    );

    this.lighting(0x9eb7c3, 0xffd49a, 1.8);

    // Curved-style hull panels

    this.box(
      0, 0.1, 6.6,
      12, 0.3, 0.5,
      this.materials.white
    );

    this.box(
      -6.7, 1.8, 0,
      0.5, 3.4, 14,
      this.materials.white
    );

    this.box(
      6.7, 1.8, 0,
      0.5, 3.4, 14,
      this.materials.white
    );

    // Captain's navigation desk

    this.table(
      0, -4.2, 3.5, 1.6, 1.25,
      this.materials.wood
    );

    // Navigation screen

    this.box(
      0, 2.5, -6.3,
      3.2, 1.8, 0.2,
      this.materials.black
    );

    this.box(
      0, 2.5, -6.15,
      2.8, 1.4, 0.05,
      this.materials.green
    );

    // Steering wheel

    const wheel = this.THREE;

    const steering = new wheel.Mesh(
      new wheel.TorusGeometry(0.55, 0.07, 8, 24),
      this.materials.darkWood
    );

    steering.position.set(0, 1.9, -5.85);
    this.group.add(steering);

    // Navigation wheel center

    this.cylinder(
      0, 1.9, -5.85,
      0.12, 0.12, 0.25,
      this.materials.gold
    );

    // Porthole windows

    for (let i = -1; i <= 1; i++) {
      const x = i * 3;

      this.cylinder(
        x, 2.8, 6.5,
        0.85, 0.85, 0.15,
        this.materials.metal
      );

      this.cylinder(
        x, 2.8, 6.38,
        0.68, 0.68, 0.08,
        this.materials.glass
      );
    }

    // Cabin sofa

    this.box(
      -3.8, 0.65, 2.0,
      2.5, 0.55, 1.2,
      this.materials.blue
    );

    this.box(
      -3.8, 1.35, 1.45,
      2.5, 1.0, 0.25,
      this.materials.blue
    );

    // Coffee table

    this.table(
      -3.8, 0.1, 1.0, 0.9, 0.55,
      this.materials.darkWood
    );

    // Storage cabinet

    this.box(
      5.4, 1.5, -3.8,
      1.5, 3.0, 1.2,
      this.materials.darkWood
    );

    // Ceiling nautical lamps

    for (let i = -1; i <= 1; i++) {
      const light = new this.THREE.PointLight(
        0xffd5a0,
        1.1,
        9
      );

      light.position.set(i * 3, 4.0, 0);
      this.group.add(light);

      this.sphere(
        i * 3, 4.3, 0,
        0.18,
        this.materials.cream
      );
    }

    // Yacht evidence

    const logbook = this.box(
      0.8, 1.55, -4.2,
      0.75, 0.08, 0.9,
      this.materials.green
    );

    this.addClue(
      logbook,
      "Captain's Logbook",
      "The ship's logbook contains an unexplained time entry."
    );

    const key = this.box(
      5.4, 1.9, -3.1,
      0.55, 0.06, 0.15,
      this.materials.gold
    );

    this.addClue(
      key,
      "Cabin Key",
      "A cabin key was found outside its assigned storage."
    );

    const navigation = this.box(
      0, 2.5, -6.0,
      0.4, 0.4, 0.08,
      this.materials.red
    );

    this.addClue(
      navigation,
      "Navigation Anomaly",
      "The navigation system shows an unusual route change."
    );

    this.currentLevel = "yacht";
  };

  // =================================


  // =========================================
  // ROOM 09: ANCIENT CATACOMBS
  // =========================================

  MysteryEnvironmentSystem.prototype.createCatacombs = function () {
    this.startRoom();

    const T = this.THREE;

    this.roomShell(
      this.materials.stone,
      this.materials.darkWood,
      this.materials.darkWall
    );

    this.lighting(0x777064, 0xff9b42, 1.5);

    // Ancient stone pillars

    for (let i = -1; i <= 1; i++) {
      const x = i * 4.5;

      this.box(
        x, 2.4, -4.5,
        0.9, 4.8, 0.9,
        this.materials.stone
      );

      this.box(
        x, 2.4, 4.5,
        0.9, 4.8, 0.9,
        this.materials.stone
      );

      this.box(
        x, 4.9, -4.5,
        1.4, 0.25, 1.4,
        this.materials.gold
      );

      this.box(
        x, 4.9, 4.5,
        1.4, 0.25, 1.4,
        this.materials.gold
      );
    }

    // Ancient sarcophagus

    this.box(
      0, 0.55, -2,
      3.2, 1.1, 1.6,
      this.materials.stone
    );

    this.box(
      0, 1.2, -2,
      3.5, 0.25, 1.8,
      this.materials.gold
    );

    // Ancient statue

    this.cylinder(
      -4.5, 0.55, -5.8,
      0.8, 1.0, 1.1,
      this.materials.darkWood
    );

    this.sphere(
      -4.5, 1.9, -5.8,
      0.65,
      this.materials.stone
    );

    // Wall torches

    for (let i = -1; i <= 1; i++) {
      const z = i * 4;

      this.box(
        -6.6, 2.8, z,
        0.2, 0.8, 0.2,
        this.materials.darkWood
      );

      const flame = new T.PointLight(
        0xff8b35,
        1.5,
        8
      );

      flame.position.set(-6.1, 3.2, z);
      this.group.add(flame);

      this.sphere(
        -6.1, 3.3, z,
        0.16,
        this.materials.red
      );

      this.box(
        6.6, 2.8, z,
        0.2, 0.8, 0.2,
        this.materials.darkWood
      );

      const flame2 = new T.PointLight(
        0xff8b35,
        1.5,
        8
      );

      flame2.position.set(6.1, 3.2, z);
      this.group.add(flame2);

      this.sphere(
        6.1, 3.3, z,
        0.16,
        this.materials.red
      );
    }

    // Ancient floor symbols

    for (let i = 0; i < 4; i++) {
      this.cylinder(
        -4.5 + i * 3,
        0.035,
        2.5,
        0.55,
        0.55,
        0.07,
        this.materials.gold
      );
    }

    // Secret stone altar

    this.box(
      4.5, 0.7, -2,
      2.2, 1.4, 1.5,
      this.materials.stone
    );

    this.box(
      4.5, 1.5, -2,
      2.4, 0.2, 1.7,
      this.materials.gold
    );

    // Evidence

    const tablet = this.box(
      4.5, 1.65, -2,
      0.75, 0.12, 0.9,
      this.materials.green
    );

    this.addClue(
      tablet,
      "Ancient Stone Tablet",
      "A tablet contains symbols that may reveal a hidden passage."
    );

    const ring = this.cylinder(
      0, 1.45, -2,
      0.24, 0.24, 0.1,
      this.materials.gold
    );

    this.addClue(
      ring,
      "Burial Ring",
      "A ring was discovered near the ancient sarcophagus."
    );

    const symbol = this.box(
      -4.5, 2.1, -5.25,
      0.45, 0.45, 0.12,
      this.materials.red
    );

    this.addClue(
      symbol,
      "Wall Inscription",
      "A strange inscription is carved into the stone wall."
    );

    this.currentLevel = "catacombs";
  };


  // =========================================
  // ROOM 10: SECRET UNDERGROUND BUNKER
  // =========================================

  MysteryEnvironmentSystem.prototype.createBunker = function () {
    this.startRoom();

    const T = this.THREE;

    this.roomShell(
      this.materials.darkWall,
      this.materials.metal,
      this.materials.black
    );

    this.lighting(0x687786, 0x4ab9ff, 1.8);

    // Heavy blast door

    this.box(
      0, 2.2, -6.65,
      4.5, 4.4, 0.35,
      this.materials.metal
    );

    // Door reinforcement

    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 1.3, 2.2, -6.4,
        0.12, 4.0, 0.12,
        this.materials.gold
      );
    }

    // Door control wheel

    const wheel = new T.Mesh(
      new T.TorusGeometry(0.55, 0.07, 8, 24),
      this.materials.gold
    );

    wheel.position.set(0, 2.2, -6.1);
    this.group.add(wheel);

    // Radar control station

    this.table(
      -3.7, -2.7, 3.5, 1.5, 1.2,
      this.materials.metal
    );

    // Radar screens

    this.box(
      -3.7, 2.5, -4.8,
      2.6, 1.7, 0.2,
      this.materials.black
    );

    this.box(
      -3.7, 2.5, -4.65,
      2.2, 1.3, 0.05,
      this.materials.green
    );

    // Radar center

    this.cylinder(
      -3.7, 2.5, -4.55,
      0.48, 0.48, 0.04,
      this.materials.green
    );

    // Radar lines

    for (let i = 0; i < 4; i++) {
      const line = this.box(
        -3.7, 2.5, -4.5,
        0.9, 0.025, 0.025,
        this.materials.cream
      );

      line.rotation.z = i * Math.PI / 4;
    }

    // Server racks

    for (let i = 0; i < 3; i++) {
      const x = 4.2 + i * 0.9;

      this.box(
        x, 2.0, -4.8,
        0.75, 3.8, 1.0,
        this.materials.black
      );

      for (let j = 0; j < 4; j++) {
        this.box(
          x, 0.7 + j * 0.85, -4.25,
          0.5, 0.08, 0.05,
          j % 2 === 0
            ? this.materials.green
            : this.materials.red
        );
      }
    }

    // Tactical command table

    this.table(
      0, 2.5, 3.5, 1.6, 1.0,
      this.materials.darkWood
    );

    // Wall monitors

    for (let i = 0; i < 3; i++) {
      this.box(
        -3 + i * 3, 3.9, -6.45,
        1.6, 1.0, 0.12,
        this.materials.black
      );

      this.box(
        -3 + i * 3, 3.9, -6.35,
        1.35, 0.75, 0.05,
        this.materials.blue
      );
    }

    // Ceiling pipes

    for (let i = 0; i < 3; i++) {
      this.cylinder(
        -4 + i * 4, 4.6, 0,
        0.1, 0.1, 12,
        this.materials.metal
      ).rotation.x = Math.PI / 2;
    }

    // Emergency lighting

    for (let i = -1; i <= 1; i++) {
      const emergency = new T.PointLight(
        0xff3535,
        0.8,
        8
      );

      emergency.position.set(i * 4, 3.8, 5);
      this.group.add(emergency);
    }

    // Bunker clues

    const access = this.box(
      0, 2.2, -5.95,
      0.45, 0.55, 0.12,
      this.materials.red
    );

    this.addClue(
      access,
      "Blast Door Access Panel",
      "The door access panel records an unauthorized entry attempt."
    );

    const data = this.box(
      4.2, 1.2, -4.0,
      0.3, 0.12, 0.25,
      this.materials.gold
    );

    this.addClue(
      data,
      "Encrypted Data Drive",
      "A data drive contains an encrypted security record."
    );

    const radarClue = this.box(
      -3.7, 2.5, -4.45,
      0.18, 0.18, 0.08,
      this.materials.red
    );

    this.addClue(
      radarClue,
      "Radar Anomaly",
      "An unknown signal appears in the bunker radar history."
    );

    this.currentLevel = "bunker";
  };


  // =========================================
  // LEVEL NAME NORMALIZATION
  // =========================================

  MysteryEnvironmentSystem.prototype.normalizeLevel = function (level) {
    const name = String(level || "").toLowerCase();

    if (name.includes("mansion") || name.includes("locked room")) {
      return "mansion";
    }

    if (name.includes("museum") || name.includes("painting")) {
      return "museum";
    }

    if (name.includes("train") || name.includes("railway")) {
      return "train";
    }

    if (name.includes("office") || name.includes("corporate") ||
        name.includes("glass tower")) {
      return "office";
    }

    if (name.includes("laboratory") || name.includes("lab")) {
      return "laboratory";
    }

    if (name.includes("hospital")) {
      return "hospital";
    }

    if (name.includes("police") || name.includes("investigation")) {
      return "police";
    }

    if (name.includes("yacht") || name.includes("ship")) {
      return "yacht";
    }

    if (name.includes("catacomb") || name.includes("crypt")) {
      return "catacombs";
    }

    if (name.includes("bunker") || name.includes("military")) {
      return "bunker";
    }

    return "museum";
  };


  // =========================================
  // LOAD SELECTED LEVEL
  // =========================================

  MysteryEnvironmentSystem.prototype.setLevel = function (level) {
    this.clear();

    const selected = this.normalizeLevel(level);

    switch (selected) {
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

      case "hospital":
        this.createHospital();
        break;

      case "police":
        this.createPoliceStation();
        break;

      case "yacht":
        this.createYacht();
        break;

      case "catacombs":
        this.createCatacombs();
        break;

      case "bunker":
        this.createBunker();
        break;

      default:
        this.createMuseum();
    }

    this.currentLevel = selected;

    return {
      level: selected,
      clues: this.interactables.length,
      success: true
    };
  };


  // =========================================
  // GET INTERACTIVE OBJECTS
  // =========================================

  MysteryEnvironmentSystem.prototype.getInteractables = function () {
    return this.interactables;
  };


  // =========================================
  // COMPATIBILITY HELPERS
  // =========================================

  MysteryEnvironmentSystem.prototype.loadLevel =
    MysteryEnvironmentSystem.prototype.setLevel;

  MysteryEnvironmentSystem.prototype.loadRoom =
    MysteryEnvironmentSystem.prototype.setLevel;


  // =========================================
  // GLOBAL EXPORT
  // =========================================

  global.MysteryEnvironmentSystem = MysteryEnvironmentSystem;

})(window);
  
 
