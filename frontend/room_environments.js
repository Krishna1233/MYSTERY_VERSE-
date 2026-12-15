
(function (global) {
  "use strict";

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
  //  PREMIUM MATERIAL SYSTEM
  // =========================================

  MysteryEnvironmentSystem.prototype.initializeMaterials = function () {
    const T = this.THREE;

    const material = (color, roughness, metalness, emissive) =>
      new T.MeshStandardMaterial({
        color: color,
        roughness: roughness === undefined ? 0.75 : roughness,
        metalness: metalness || 0,
        emissive: emissive || 0x000000
      });

    this.materials = {
      black: material(0x10151d, 0.45),
      dark: material(0x202936, 0.5),
      darkWall: material(0x293443, 0.8),
      stone: material(0x77766e, 0.9),
      concrete: material(0x737d86, 0.85),
      wood: material(0x79502f, 0.8),
      darkWood: material(0x38251b, 0.75),
      floorWood: material(0x65452e, 0.85),
      marble: material(0xadb9c2, 0.35),
      white: material(0xe7edf0, 0.7),
      cream: material(0xd9c9a4, 0.65),
      blue: material(0x24577b, 0.5),
      darkBlue: material(0x102e48, 0.55),
      red: material(0xa62f32, 0.5),
      green: material(0x247c61, 0.45, 0.1, 0x062b18),
      gold: material(0xc49a43, 0.35, 0.65),
      metal: material(0x89949c, 0.3, 0.8),
      glass: new T.MeshPhysicalMaterial({
        color: 0x8ec8df,
        transparent: true,
        opacity: 0.24,
        roughness: 0.12,
        metalness: 0.1
      }),
      screen: material(0x071b27, 0.2, 0.2, 0x063a56),
      purple: material(0x60447e, 0.5)
    };
  };

  // =========================================
  //  CORE ROOM SYSTEM
  // =========================================

  MysteryEnvironmentSystem.prototype.clear = function () {
    if (this.group) {
      this.scene.remove(this.group);

      this.group.traverse(function (object) {
        if (object.geometry) {
          object.geometry.dispose();
        }
      });
    }

    this.group = null;
    this.interactables = [];
  };

  MysteryEnvironmentSystem.prototype.startRoom = function () {
    this.group = new this.THREE.Group();
    this.scene.add(this.group);
    this.interactables = [];
  };

  MysteryEnvironmentSystem.prototype.addMesh = function (mesh) {
    this.group.add(mesh);
    return mesh;
  };

  // =========================================
  //  3D OBJECT HELPERS
  // =========================================

  MysteryEnvironmentSystem.prototype.box = function (
    x, y, z, w, h, d, material
  ) {
    const geometry = new this.THREE.BoxGeometry(w, h, d);
    const mesh = new this.THREE.Mesh(geometry, material);

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    return this.addMesh(mesh);
  };

  MysteryEnvironmentSystem.prototype.cylinder = function (
    x, y, z, radiusTop, radiusBottom, height, material
  ) {
    const geometry = new this.THREE.CylinderGeometry(
      radiusTop,
      radiusBottom,
      height,
      20
    );

    const mesh = new this.THREE.Mesh(geometry, material);

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    return this.addMesh(mesh);
  };

  MysteryEnvironmentSystem.prototype.sphere = function (
    x, y, z, radius, material
  ) {
    const geometry = new this.THREE.SphereGeometry(
      radius, 20, 16
    );

    const mesh = new this.THREE.Mesh(geometry, material);

    mesh.position.set(x, y, z);
    mesh.castShadow = true;

    return this.addMesh(mesh);
  };

  // =========================================
  //  LIGHTING SYSTEM
  // =========================================

  MysteryEnvironmentSystem.prototype.lighting = function (
    ambientColor, pointColor, intensity
  ) {
    const T = this.THREE;

    const ambient = new T.AmbientLight(
      ambientColor || 0xffffff,
      0.65
    );

    this.group.add(ambient);

    const main = new T.PointLight(
      pointColor || 0xffd49a,
      intensity || 1.6,
      28
    );

    main.position.set(0, 4.3, 0);
    main.castShadow = true;

    this.group.add(main);

    const fill = new T.PointLight(
      0x8ab8e0,
      0.45,
      22
    );

    fill.position.set(-4, 2.8, 4);
    this.group.add(fill);
  };

  // =========================================
  //  ROOM SHELL
  // =========================================

  MysteryEnvironmentSystem.prototype.roomShell = function (
    wallMaterial, floorMaterial, ceilingMaterial
  ) {
    this.box(0, -0.18, 0, 14, 0.36, 14, floorMaterial);

    this.box(0, 4.9, 0, 14, 0.25, 14, ceilingMaterial);

    this.box(0, 2.35, -6.9, 14, 4.7, 0.2, wallMaterial);

    this.box(0, 2.35, 6.9, 14, 4.7, 0.2, wallMaterial);

    this.box(-6.9, 2.35, 0, 0.2, 4.7, 14, wallMaterial);

    this.box(6.9, 2.35, 0, 0.2, 4.7, 14, wallMaterial);

    // Decorative wall trims
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 4.4, 0.16, -6.77,
        4.0, 0.16, 0.08,
        this.materials.gold
      );

      this.box(
        i * 4.4, 0.16, 6.77,
        4.0, 0.16, 0.08,
        this.materials.gold
      );
    }
  };

  // =========================================
  //  FURNITURE HELPERS
  // =========================================

  MysteryEnvironmentSystem.prototype.table = function (
    x, z, width, depth, height, material
  ) {
    const top = this.box(
      x, height, z,
      width, 0.16, depth,
      material
    );

    const legHeight = height - 0.08;

    for (let sx of [-1, 1]) {
      for (let sz of [-1, 1]) {
        this.box(
          x + sx * (width / 2 - 0.12),
          legHeight / 2,
          z + sz * (depth / 2 - 0.12),
          0.12, legHeight, 0.12,
          this.materials.metal
        );
      }
    }

    return top;
  };

  MysteryEnvironmentSystem.prototype.chair = function (
    x, z, material
  ) {
    this.box(
      x, 0.65, z,
      0.9, 0.16, 0.85,
      material
    );

    this.box(
      x, 1.25, z + 0.36,
      0.9, 1.1, 0.14,
      material
    );

    for (let sx of [-1, 1]) {
      for (let sz of [-1, 1]) {
        this.box(
          x + sx * 0.34,
          0.32,
          z + sz * 0.3,
          0.1, 0.65, 0.1,
          this.materials.darkWood
        );
      }
    }
  };

  // =========================================
  //  CLUE / EVIDENCE SYSTEM
  // =========================================

  MysteryEnvironmentSystem.prototype.addClue = function (
    mesh, clueName, clueDescription
  ) {
    mesh.userData = mesh.userData || {};

    mesh.userData.isClue = true;
    mesh.userData.clueName = clueName;
    mesh.userData.clueDescription = clueDescription;

    this.interactables.push({
      mesh: mesh,
      name: clueName,
      description: clueDescription,
      collected: false
    });

    return mesh;
  };

  // =========================================
  //  ROOM 01: ABANDONED MANSION
  // =========================================

  MysteryEnvironmentSystem.prototype.createMansion = function () {
    this.startRoom();

    this.roomShell(
      this.materials.darkWall,
      this.materials.floorWood,
      this.materials.dark
    );

    this.lighting(
      0x777080,
      0xffb36b,
      1.8
    );

    // Grand entrance door
    this.box(
      0, 2.0, -6.72,
      2.5, 4.0, 0.18,
      this.materials.darkWood
    );

    this.box(
      0, 2.0, -6.58,
      2.1, 3.6, 0.08,
      this.materials.wood
    );

    // Door handle
    this.sphere(
      0.82, 1.8, -6.45,
      0.1,
      this.materials.gold
    );

    // Fireplace
    this.box(
      -4.7, 1.4, -6.55,
      3.0, 2.8, 0.3,
      this.materials.stone
    );

    this.box(
      -4.7, 0.65, -6.34,
      1.5, 1.1, 0.12,
      this.materials.black
    );

    const fire = new this.THREE.PointLight(
      0xff6728, 1.2, 5
    );

    fire.position.set(-4.7, 1.0, -5.8);
    this.group.add(fire);

    // Sofa
    this.box(
      -3.5, 0.65, 2.2,
      3.4, 0.65, 1.1,
      this.materials.purple
    );

    this.box(
      -3.5, 1.25, 2.65,
      3.4, 1.0, 0.25,
      this.materials.purple
    );

    // Central table
    this.table(
      1.0, 1.5,
      2.2, 1.4, 0.85,
      this.materials.darkWood
    );

    // Antique cabinet
    this.box(
      4.9, 1.5, -3.6,
      1.4, 3.0, 1.0,
      this.materials.darkWood
    );

    this.box(
      4.9, 1.5, -3.04,
      1.15, 2.7, 0.06,
      this.materials.wood
    );

    // Wall paintings
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3.7, 3.0, 6.72,
        1.5, 1.8, 0.08,
        this.materials.gold
      );

      this.box(
        i * 3.7, 3.0, 6.65,
        1.25, 1.55, 0.04,
        this.materials.purple
      );
    }

    // Clue 1: Antique Diary
    const diary = this.box(
      4.7, 3.08, -3.0,
      0.55, 0.12, 0.7,
      this.materials.green
    );

    this.addClue(
      diary,
      "Antique Diary",
      "A dusty diary contains a hidden handwritten message."
    );

    // Clue 2: Broken Clock
    const clock = this.box(
      4.8, 2.1, -6.05,
      0.18, 0.18, 0.12,
      this.materials.gold
    );

    this.addClue(
      clock,
      "Broken Clock",
      "The clock stopped at a suspicious time."
    );

    // Clue 3: Hidden Floor Object
    const carpet = this.box(
      0, 0.08, 1.2,
      0.5, 0.04, 0.5,
      this.materials.metal
    );

    this.addClue(
      carpet,
      "Hidden Floor Object",
      "Something metallic is hidden near the carpet."
    );

    this.currentLevel = "mansion";
  };

  // =========================================
  //  ROOM 02: MYSTERY MUSEUM
  // =========================================

  MysteryEnvironmentSystem.prototype.createMuseum = function () {
    this.startRoom();

    this.roomShell(
      this.materials.concrete,
      this.materials.marble,
      this.materials.white
    );

    this.lighting(
      0xc4d2dc,
      0x9edcff,
      1.8
    );

    // Central exhibition platform
    this.cylinder(
      0, 0.25, 0,
      2.1, 2.1, 0.5,
      this.materials.dark
    );

    this.cylinder(
      0, 0.55, 0,
      1.7, 1.7, 0.12,
      this.materials.gold
    );

    // Glass artifact enclosure
    this.box(
      0, 1.75, 0,
      1.8, 2.3, 1.8,
      this.materials.glass
    );

    this.box(
      0, 0.7, 0,
      1.9, 0.15, 1.9,
      this.materials.dark
    );

    // Side display cabinets
    for (let x of [-4.5, 4.5]) {
      this.box(
        x, 1.3, -2.5,
        1.6, 2.5, 1.0,
        this.materials.dark
      );

      this.box(
        x, 1.35, -1.95,
        1.35, 1.9, 0.05,
        this.materials.glass
      );

      this.box(
        x, 0.2, -2.5,
        1.8, 0.2, 1.2,
        this.materials.gold
      );
    }

    // Museum wall paintings
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3.6, 2.8, -6.72,
        1.7, 1.8, 0.08,
        this.materials.gold
      );

      this.box(
        i * 3.6, 2.8, -6.65,
        1.45, 1.55, 0.04,
        this.materials.purple
      );
    }

    // Security desk
    this.table(
      4.3, 3.7,
      2.0, 1.2, 1.0,
      this.materials.darkWood
    );

    this.box(
      4.3, 2.0, 3.0,
      1.2, 0.8, 0.12,
      this.materials.screen
    );

    // Museum spotlights
    for (let i = -1; i <= 1; i++) {
      const light = new this.THREE.SpotLight(
        0xffe5b0,
        1.8,
        10,
        Math.PI / 5,
        0.5
      );

      light.position.set(i * 3, 4.6, 0);
      light.target.position.set(i * 3, 0, 0);

      this.group.add(light);
      this.group.add(light.target);
    }

    // Clue 1: Strange Footprint
    const footprint = this.box(
      -2.5, 0.06, 2.8,
      0.55, 0.04, 0.9,
      this.materials.dark
    );

    this.addClue(
      footprint,
      "Strange Footprint",
      "A muddy footprint was found near the exhibition area."
    );

    // Clue 2: Security Sensor
    const sensor = this.box(
      4.3, 2.5, 2.95,
      0.25, 0.2, 0.12,
      this.materials.red
    );

    this.addClue(
      sensor,
      "Security Sensor",
      "The security sensor recorded an unusual interruption."
    );

    // Clue 3: Museum Window
    const windowClue = this.box(
      -5.8, 2.5, -6.65,
      0.4, 0.4, 0.1,
      this.materials.gold
    );

    this.addClue(
      windowClue,
      "Museum Window",
      "A mark on the window suggests an unusual entry."
    );

    this.currentLevel = "museum";
  };

  // =========================================
  // ROOM 03: MIDNIGHT TRAIN
  // =========================================

  MysteryEnvironmentSystem.prototype.createTrain = function () {
    this.startRoom();

    this.roomShell(
      this.materials.darkBlue,
      this.materials.dark,
      this.materials.dark
    );

    this.lighting(0x52677e, 0x77bfff, 1.7);

    // Train windows
    for (let i = -1; i <= 1; i++) {
      const x = i * 4;

      this.box(
        x, 2.9, -6.72,
        2.5, 1.5, 0.08,
        this.materials.metal
      );

      this.box(
        x, 2.9, -6.63,
        2.25, 1.25, 0.04,
        this.materials.screen
      );

      this.box(
        x, 3.72, -6.55,
        2.7, 0.12, 0.12,
        this.materials.gold
      );
    }

    // Passenger seats
    for (let i = -1; i <= 1; i++) {
      const x = i * 4;

      this.box(
        x, 0.65, -2.2,
        2.3, 0.7, 1.1,
        this.materials.blue
      );

      this.box(
        x, 1.35, -2.65,
        2.3, 1.1, 0.3,
        this.materials.blue
      );

      this.box(
        x, 0.65, 2.2,
        2.3, 0.7, 1.1,
        this.materials.blue
      );

      this.box(
        x, 1.35, 2.65,
        2.3, 1.1, 0.3,
        this.materials.blue
      );
    }

    // Overhead luggage racks
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 4, 3.8, -2.3,
        2.7, 0.12, 0.7,
        this.materials.metal
      );

      this.box(
        i * 4, 3.8, 2.3,
        2.7, 0.12, 0.7,
        this.materials.metal
      );
    }

    // Passenger luggage
    this.box(
      -4.4, 2.0, -2.3,
      0.8, 0.7, 0.55,
      this.materials.darkWood
    );

    this.box(
      4.3, 2.0, 2.3,
      0.9, 0.7, 0.6,
      this.materials.red
    );

    // Compartment doors
    this.box(
      -6.65, 2.0, 0,
      0.1, 3.8, 2.4,
      this.materials.metal
    );

    this.box(
      6.65, 2.0, 0,
      0.1, 3.8, 2.4,
      this.materials.metal
    );

    // Ceiling lamps
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3.5, 4.55, 0,
        1.2, 0.08, 0.35,
        this.materials.cream
      );

      const lamp = new this.THREE.PointLight(
        0xffdba0, 0.8, 6
      );

      lamp.position.set(i * 3.5, 4.0, 0);
      this.group.add(lamp);
    }

    // Train clues
    const ticket = this.box(
      -4.3, 2.4, -2.0,
      0.35, 0.04, 0.55,
      this.materials.cream
    );

    this.addClue(
      ticket,
      "Passenger Ticket",
      "A passenger ticket carries an unexplained handwritten mark."
    );

    const briefcase = this.box(
      4.3, 2.4, 2.3,
      0.55, 0.45, 0.35,
      this.materials.darkWood
    );

    this.addClue(
      briefcase,
      "Passenger Briefcase",
      "A briefcase was left behind during the journey."
    );

    const windowMark = this.box(
      0, 2.9, -6.55,
      0.2, 0.2, 0.08,
      this.materials.red
    );

    this.addClue(
      windowMark,
      "Window Mark",
      "A strange mark appears on the train window."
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

    this.lighting(0xc4d9e8, 0x8acfff, 1.8);

    // Glass partition walls
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3.6, 2.0, -2.0,
        0.12, 4.0, 5.0,
        this.materials.glass
      );

      this.box(
        i * 3.6, 4.0, -2.0,
        0.18, 0.12, 5.0,
        this.materials.metal
      );
    }

    // Executive desk
    this.table(
      0, -3.0,
      3.0, 1.5, 1.1,
      this.materials.darkWood
    );

    this.chair(
      0, -4.4,
      this.materials.dark
    );

    // Executive computer
    this.box(
      0, 2.0, -3.5,
      1.5, 1.0, 0.15,
      this.materials.black
    );

    this.box(
      0, 2.0, -3.39,
      1.3, 0.78, 0.04,
      this.materials.screen
    );

    // Keyboard
    this.box(
      0, 1.22, -2.65,
      1.0, 0.05, 0.35,
      this.materials.metal
    );

    // Conference table
    this.table(
      0, 2.0,
      3.8, 1.6, 0.95,
      this.materials.wood
    );

    // Conference chairs
    for (let i = -1; i <= 1; i++) {
      this.chair(
        i * 1.3, 0.75,
        this.materials.blue
      );
    }

    // Filing cabinets
    for (let i = 0; i < 3; i++) {
      this.box(
        5.2, 1.4 - i * 0.05, -4.0 + i * 1.3,
        1.2, 2.8, 0.9,
        this.materials.metal
      );

      for (let j = 0; j < 3; j++) {
        this.box(
          5.2, 0.55 + j * 0.75, -3.5 + i * 1.3,
          0.85, 0.08, 0.04,
          this.materials.gold
        );
      }
    }

    // CCTV camera
    const camera = new this.THREE.Group();

    const cameraBody = new this.THREE.Mesh(
      new this.THREE.BoxGeometry(0.65, 0.28, 0.35),
      this.materials.black
    );

    camera.add(cameraBody);

    const cameraLens = new this.THREE.Mesh(
      new this.THREE.CylinderGeometry(
        0.12, 0.12, 0.18, 16
      ),
      this.materials.blue
    );

    cameraLens.rotation.x = Math.PI / 2;
    cameraLens.position.z = 0.22;
    camera.add(cameraLens);

    camera.position.set(-5.9, 4.1, -5.9);
    this.group.add(camera);

    // Glass tower windows
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 4.2, 2.5, 6.78,
        3.5, 3.7, 0.08,
        this.materials.glass
      );

      this.box(
        i * 4.2, 2.5, 6.68,
        0.08, 3.8, 0.12,
        this.materials.metal
      );
    }

    // Office ceiling lights
    for (let i = -1; i <= 1; i++) {
      this.box(
        i * 3.5, 4.65, 0,
        1.7, 0.08, 0.5,
        this.materials.cream
      );

      const light = new this.THREE.PointLight(
        0xe0f4ff, 0.65, 7
      );

      light.position.set(i * 3.5, 4.0, 0);
      this.group.add(light);
    }

    // Office clues
    const proposal = this.box(
      0.65, 1.22, -3.0,
      0.65, 0.05, 0.85,
      this.materials.green
    );

    this.addClue(
      proposal,
      "Confidential Proposal",
      "A confidential business proposal was left on the executive desk."
    );

    const usb = this.box(
      1.2, 1.23, -3.0,
      0.25, 0.06, 0.12,
      this.materials.red
    );

    this.addClue(
      usb,
      "Unknown USB Drive",
      "An unknown USB drive may contain deleted office records."
    );

    const cctv = this.box(
      -5.9, 4.0, -5.6,
      0.18, 0.18, 0.18,
      this.materials.red
    );

    this.addClue(
      cctv,
      "CCTV Indicator",
      "The security camera indicator suggests an interruption in recording."
    );

    this.currentLevel = "office";
  };

  // ==========================================
  // ROOM 05: HIDDEN LABORATORY
  // ==========================================

  MysteryEnvironmentSystem.prototype.createLaboratory = function () {
    this.startRoom();
    this.lighting(0x8fcfff, 1.0);
    this.roomShell(this.materials.darkBlue, this.materials.concrete, this.materials.dark);

    // Laboratory glass walls
    for (let i = 0; i < 4; i++) {
      this.box(-5.8 + i * 3.8, 1.8, -6.8, 2.8, 3.2, 0.12, this.materials.glass);
    }

    // Main experiment table
    this.table(0, -1.5, 4.2, 2.0, 1.2, this.materials.metal);

    // Laboratory machines
    for (let i = 0; i < 3; i++) {
      this.box(-4.5 + i * 4.5, 1.4, -3.8, 1.5, 2.5, 1.2, this.materials.dark);
      this.box(-4.5 + i * 4.5, 2.8, -3.15, 1.0, 0.5, 0.08, this.materials.screen);
    }

    // Chemical containers
    for (let i = 0; i < 5; i++) {
      this.cylinder(-1.5 + i * 0.7, 2.0, -1.5, 0.16, 0.65, this.materials.green);
    }

    // Research cabinets
    this.box(-5.8, 1.5, 3.5, 1.6, 3.0, 1.0, this.materials.metal);
    this.box(5.8, 1.5, 3.5, 1.6, 3.0, 1.0, this.materials.metal);

    // Warning lights
    this.sphere(-5.8, 3.3, 3.5, 0.18, this.materials.red);
    this.sphere(5.8, 3.3, 3.5, 0.18, this.materials.green);

    // Clues
    this.addClue(
      this.box(-1.4, 1.45, -1.5, 0.35, 0.08, 0.25, this.materials.gold),
      "Research File",
      "A classified research file contains suspicious experiment records."
    );

    this.addClue(
      this.cylinder(2.5, 1.7, -1.5, 0.16, 0.55, this.materials.purple),
      "Unknown Chemical",
      "An unidentified chemical sample may reveal the laboratory secret."
    );

    this.addClue(
      this.box(5.8, 2.0, 3.5, 0.45, 0.35, 0.08, this.materials.red),
      "Security Override",
      "A security override device shows signs of recent use."
    );

    this.currentLevel = "laboratory";
  };


  // ==========================================
  // ROOM 06: ABANDONED HOSPITAL
  // ==========================================

  MysteryEnvironmentSystem.prototype.createHospital = function () {
    this.startRoom();
    this.lighting(0xb8dfff, 0.9);
    this.roomShell(this.materials.cream, this.materials.concrete, this.materials.white);

    // Hospital beds
    for (let i = 0; i < 3; i++) {
      const x = -4.5 + i * 4.5;

      this.box(x, 0.65, -2.5, 2.4, 0.25, 3.2, this.materials.white);
      this.box(x, 1.0, -3.8, 2.4, 0.8, 0.2, this.materials.cream);
      this.box(x, 0.9, -1.0, 2.6, 0.12, 0.12, this.materials.metal);

      // Bedside monitor
      this.box(x + 1.2, 1.8, -2.5, 0.55, 0.7, 0.15, this.materials.screen);
      this.box(x + 1.2, 1.3, -2.5, 0.12, 0.7, 0.12, this.materials.metal);
    }

    // Medical cabinet
    this.box(-5.7, 1.6, 3.5, 1.5, 3.2, 1.0, this.materials.white);

    // Reception desk
    this.table(4.5, 3.8, 3.0, 1.2, 1.1, this.materials.wood);

    // Medical equipment
    for (let i = 0; i < 4; i++) {
      this.cylinder(-3.5 + i * 1.1, 1.4, 2.0, 0.16, 0.8, this.materials.green);
    }

    // Emergency light
    this.box(0, 3.8, -6.45, 1.4, 0.45, 0.08, this.materials.red);

    // Clues
    this.addClue(
      this.box(-4.5, 1.2, -2.5, 0.5, 0.08, 0.35, this.materials.gold),
      "Patient Record",
      "A patient record contains an unexplained change in medical history."
    );

    this.addClue(
      this.box(0, 1.8, -2.5, 0.45, 0.3, 0.12, this.materials.blue),
      "Monitor Log",
      "The medical monitor recorded an unusual interruption."
    );

    this.addClue(
      this.box(4.5, 1.3, 3.8, 0.5, 0.12, 0.35, this.materials.red),
      "Reception Key",
      "A key found at reception may unlock a restricted hospital area."
    );

    this.currentLevel = "hospital";
  };


  // ==========================================
  // ROOM 07: POLICE STATION
  // ==========================================

  MysteryEnvironmentSystem.prototype.createPoliceStation = function () {
    this.startRoom();
    this.lighting(0xa8cfff, 1.0);
    this.roomShell(this.materials.blue, this.materials.concrete, this.materials.darkBlue);

    // Police investigation desks
    for (let i = 0; i < 3; i++) {
      const x = -4.5 + i * 4.5;

      this.table(x, -2.5, 2.6, 1.5, 1.1, this.materials.darkWood);
      this.box(x, 1.8, -2.5, 1.0, 0.7, 0.12, this.materials.screen);
      this.chair(x, -0.8, this.materials.dark);
    }

    // Evidence board
    this.box(0, 2.4, -6.35, 5.5, 2.2, 0.12, this.materials.wood);

    // Evidence photographs
    for (let i = 0; i < 4; i++) {
      this.box(-1.8 + i * 1.2, 2.5, -6.22, 0.65, 0.75, 0.05, this.materials.white);
    }

    // Filing cabinets
    this.box(-5.8, 1.4, 3.8, 1.5, 2.8, 1.0, this.materials.metal);
    this.box(5.8, 1.4, 3.8, 1.5, 2.8, 1.0, this.materials.metal);

    // Police badge display
    this.cylinder(0, 2.0, 4.0, 0.55, 0.12, this.materials.gold);

    // Security camera
    this.box(5.8, 3.8, -5.8, 0.65, 0.4, 0.65, this.materials.dark);
    this.cylinder(5.8, 3.8, -5.4, 0.16, 0.15, this.materials.red);

    // Clues
    this.addClue(
      this.box(-4.5, 1.35, -2.5, 0.5, 0.08, 0.35, this.materials.gold),
      "Case File",
      "An old case file contains a missing page and an unusual signature."
    );

    this.addClue(
      this.box(0, 2.5, -6.15, 0.45, 0.55, 0.08, this.materials.red),
      "Crime Photograph",
      "A photograph reveals an overlooked detail from the crime scene."
    );

    this.addClue(
      this.box(5.8, 1.8, 3.8, 0.45, 0.3, 0.08, this.materials.blue),
      "Evidence Locker",
      "A restricted evidence locker contains an unexplained item."
    );

    this.currentLevel = "police";
  };

  // ==========================================
  // ROOM 08: LUXURY YACHT
  // ==========================================

  MysteryEnvironmentSystem.prototype.createYacht = function () {
    this.startRoom();
    this.lighting(0x9edfff, 1.1);
    this.roomShell(this.materials.darkBlue, this.materials.wood, this.materials.white);

    // Yacht panoramic windows
    for (let i = 0; i < 4; i++) {
      this.box(-5.5 + i * 3.7, 2.5, -6.35, 2.8, 1.8, 0.1, this.materials.glass);
    }

    // Luxury seating
    this.box(-3.8, 0.8, -2.8, 3.0, 0.7, 1.3, this.materials.darkBlue);
    this.box(-3.8, 1.2, -3.3, 3.0, 0.7, 0.35, this.materials.blue);

    this.box(3.8, 0.8, -2.8, 3.0, 0.7, 1.3, this.materials.darkBlue);
    this.box(3.8, 1.2, -3.3, 3.0, 0.7, 0.35, this.materials.blue);

    // Center dining table
    this.table(0, 0.5, 3.0, 1.8, 1.1, this.materials.darkWood);

    // Luxury bar
    this.box(-5.4, 1.4, 3.5, 1.5, 2.5, 1.0, this.materials.wood);
    for (let i = 0; i < 3; i++) {
      this.cylinder(-5.7 + i * 0.3, 2.0, 3.5, 0.12, 0.5, this.materials.gold);
    }

    // Navigation console
    this.table(4.8, 3.5, 2.0, 1.3, 1.2, this.materials.metal);
    this.box(4.8, 2.0, 3.5, 1.0, 0.8, 0.12, this.materials.screen);

    // Ceiling lights
    for (let i = 0; i < 4; i++) {
      this.sphere(-4.5 + i * 3, 4.3, 0, 0.16, this.materials.gold);
    }

    // Clues
    this.addClue(
      this.box(0, 1.7, 0.5, 0.45, 0.08, 0.3, this.materials.gold),
      "Captain's Journal",
      "The captain's journal describes an unexplained meeting aboard the yacht."
    );

    this.addClue(
      this.box(-5.4, 1.8, 3.5, 0.35, 0.08, 0.3, this.materials.red),
      "Hidden Key",
      "A small key was concealed behind the luxury bar."
    );

    this.addClue(
      this.box(4.8, 2.5, 3.5, 0.35, 0.3, 0.08, this.materials.blue),
      "Navigation Record",
      "The navigation console contains a suspicious route entry."
    );

    this.currentLevel = "yacht";
  };


  // ==========================================
  // ROOM 09: ANCIENT CATACOMBS
  // ==========================================

  MysteryEnvironmentSystem.prototype.createCatacombs = function () {
    this.startRoom();
    this.lighting(0xffc47a, 0.8);
    this.roomShell(this.materials.dark, this.materials.stone, this.materials.dark);

    // Ancient stone pillars
    for (let i = 0; i < 5; i++) {
      const x = -5.5 + i * 2.7;

      this.cylinder(x, 2.0, -5.0, 0.45, 4.0, this.materials.stone);
      this.cylinder(x, 0.25, -5.0, 0.65, 0.35, this.materials.darkWood);
      this.cylinder(x, 3.8, -5.0, 0.65, 0.35, this.materials.darkWood);
    }

    // Ancient sarcophagus
    this.box(0, 0.6, -1.5, 3.8, 1.0, 2.0, this.materials.darkWood);
    this.box(0, 1.2, -1.5, 4.0, 0.25, 2.2, this.materials.gold);

    // Stone altar
    this.box(0, 0.9, 4.0, 2.8, 1.5, 1.8, this.materials.stone);

    // Wall symbols
    for (let i = 0; i < 4; i++) {
      this.box(-4.5 + i * 3, 2.5, -6.25, 0.65, 0.8, 0.08, this.materials.gold);
    }

    // Ancient torches
    for (let i = 0; i < 4; i++) {
      const x = -5.0 + i * 3.3;

      this.cylinder(x, 1.8, 5.8, 0.12, 1.8, this.materials.metal);
      this.sphere(x, 2.8, 5.8, 0.22, this.materials.red);
    }

    // Clues
    this.addClue(
      this.box(0, 1.4, -1.5, 0.55, 0.08, 0.4, this.materials.gold),
      "Ancient Inscription",
      "An ancient inscription contains a mysterious sequence of symbols."
    );

    this.addClue(
      this.box(-1.2, 1.8, -1.5, 0.45, 0.12, 0.3, this.materials.red),
      "Burial Artifact",
      "A hidden artifact was placed inside the ancient sarcophagus."
    );

    this.addClue(
      this.box(0, 1.8, 4.0, 0.45, 0.12, 0.35, this.materials.purple),
      "Secret Relic",
      "A strange relic on the altar may reveal the catacomb's secret."
    );

    this.currentLevel = "catacombs";
  };


  // ==========================================
  // ROOM 10: SECRET BUNKER
  // ==========================================

  MysteryEnvironmentSystem.prototype.createBunker = function () {
    this.startRoom();
    this.lighting(0x9bb7c9, 0.9);
    this.roomShell(this.materials.darkBlue, this.materials.concrete, this.materials.dark);

    // Reinforced bunker walls
    for (let i = 0; i < 4; i++) {
      this.box(-5.5 + i * 3.7, 2.0, -6.45, 2.5, 3.5, 0.2, this.materials.metal);
    }

    // Central command table
    this.table(0, 0, 4.5, 2.5, 1.2, this.materials.darkWood);

    // Command screens
    for (let i = 0; i < 3; i++) {
      this.box(-3.8 + i * 3.8, 2.5, -5.8, 2.0, 1.5, 0.12, this.materials.screen);
    }

    // Server racks
    for (let i = 0; i < 3; i++) {
      const x = -5.0 + i * 5.0;

      this.box(x, 1.8, 4.5, 1.5, 3.5, 1.0, this.materials.metal);

      for (let j = 0; j < 3; j++) {
        this.box(x, 1.0 + j * 0.8, 3.95, 0.8, 0.15, 0.08, this.materials.green);
      }
    }

    // Emergency control panel
    this.box(5.5, 1.8, -1.0, 1.2, 2.2, 0.3, this.materials.dark);
    this.box(5.5, 2.0, -0.8, 0.7, 0.6, 0.08, this.materials.red);

    // Ventilation pipes
    for (let i = 0; i < 3; i++) {
      this.cylinder(-4 + i * 4, 4.5, 0, 0.12, 8.0, this.materials.metal);
    }

    // Clues
    this.addClue(
      this.box(0, 1.5, 0, 0.5, 0.08, 0.35, this.materials.gold),
      "Encrypted Document",
      "An encrypted document contains a hidden bunker operation report."
    );

    this.addClue(
      this.box(-5, 2.0, 4.0, 0.4, 0.35, 0.08, this.materials.blue),
      "Server Data",
      "A server rack contains evidence of an unauthorized data transfer."
    );

    this.addClue(
      this.box(5.5, 2.0, -0.8, 0.35, 0.35, 0.08, this.materials.red),
      "Emergency Override",
      "The emergency panel was activated shortly before the incident."
    );

    this.currentLevel = "bunker";
  };

  // ==========================================
  // MYSTERYVERSE LEVEL SYSTEM
  // FINAL INTEGRATION
  // ==========================================

  MysteryEnvironmentSystem.prototype.normalizeLevel = function (level) {
    const value = String(level || "").toLowerCase().trim();

    const levels = {
      "mansion": "mansion",
      "locked room": "mansion",
      "abandoned mansion": "mansion",

      "museum": "museum",
      "missing artifact": "museum",
      "forgotten museum": "museum",
      "vanishing painting": "museum",

      "train": "train",
      "midnight train": "train",

      "office": "office",
      "corporate secret": "office",
      "glass tower office": "office",

      "laboratory": "laboratory",
      "lab": "laboratory",
      "hidden laboratory": "laboratory",

      "hospital": "hospital",
      "abandoned hospital": "hospital",

      "police": "police",
      "police station": "police",
      "police headquarters": "police",

      "yacht": "yacht",
      "luxury yacht": "yacht",

      "catacombs": "catacombs",
      "ancient catacombs": "catacombs",

      "bunker": "bunker",
      "secret bunker": "bunker"
    };

    return levels[value] || "mansion";
  };


  // ==========================================
  // LOAD SELECTED ROOM
  // ==========================================

  MysteryEnvironmentSystem.prototype.setLevel = function (level) {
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
        this.createMansion();
        break;
    }

    return {
      level: this.currentLevel,
      interactables: this.interactables
    };
  };


  // ==========================================
  // INTERACTION ACCESS
  // ==========================================

  MysteryEnvironmentSystem.prototype.getInteractables = function () {
    return this.interactables || [];
  };


  MysteryEnvironmentSystem.prototype.getClues = function () {
    return this.getInteractables();
  };


  // ==========================================
  // BACKWARD COMPATIBILITY
  // ==========================================

  MysteryEnvironmentSystem.prototype.loadLevel = function (level) {
    return this.setLevel(level);
  };

  MysteryEnvironmentSystem.prototype.loadRoom = function (level) {
    return this.setLevel(level);
  };

  MysteryEnvironmentSystem.prototype.createRoom = function (level) {
    return this.setLevel(level);
  };


  // ==========================================
  // GLOBAL EXPORT
  // ==========================================

  global.MysteryEnvironmentSystem = MysteryEnvironmentSystem;

})(window);
