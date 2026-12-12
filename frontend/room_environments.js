
(function (global) {
"use strict";

class MysteryRoomEnvironments {

  constructor(scene, THREE, camera, renderer) {
    this.scene = scene;
    this.THREE = THREE;
    this.camera = camera;
    this.renderer = renderer;

    this.group = null;
    this.clues = [];
    this.currentLevel = null;
    this.clock = 0;

    this.themes = {
      mansion: {
        floor: 0x241915, wall: 0x38251f,
        ceiling: 0x17100e, fog: 0x100908,
        light: 0xc58a50
      },
      museum: {
        floor: 0x292323, wall: 0x393235,
        ceiling: 0x171417, fog: 0x100d11,
        light: 0xd5b77e
      },
      train: {
        floor: 0x29211c, wall: 0x37302b,
        ceiling: 0x171615, fog: 0x0c0c10,
        light: 0x91b5d0
      },
      laboratory: {
        floor: 0x202b2b, wall: 0x293638,
        ceiling: 0x111b1d, fog: 0x091314,
        light: 0x72d0c7
      },
      office: {
        floor: 0x252321, wall: 0x34302c,
        ceiling: 0x171615, fog: 0x100e0c,
        light: 0xd3a46a
      },
      forest: {
        floor: 0x182018, wall: 0x253126,
        ceiling: 0x101710, fog: 0x0a120b,
        light: 0x9aaa70
      },
      temple: {
        floor: 0x30271e, wall: 0x3c3025,
        ceiling: 0x17110d, fog: 0x100c08,
        light: 0xd0a15a
      },
      bunker: {
        floor: 0x242829, wall: 0x303638,
        ceiling: 0x171c1d, fog: 0x0a1012,
        light: 0x91a4aa
      },
      hospital: {
        floor: 0x30383a, wall: 0x394447,
        ceiling: 0x1a2224, fog: 0x0c1214,
        light: 0x9bcbd2
      },
      prison: {
        floor: 0x282625, wall: 0x393432,
        ceiling: 0x191615, fog: 0x100d0c,
        light: 0xb18a61
      }
    };

    this.materials = {
      floor: this.mat(0x29201b, 0.1, 0.85),
      wall: this.mat(0x332522, 0, 0.9),
      dark: this.mat(0x100d0c, 0.1, 0.9),
      wood: this.mat(0x493025, 0.1, 0.75),
      metal: this.mat(0x77716b, 0.8, 0.35),
      gold: this.mat(0x98703b, 0.65, 0.35),
      red: this.mat(0x76272b, 0.1, 0.65),
      blue: this.mat(0x456b75, 0.1, 0.7),
      stone: this.mat(0x74604a, 0.15, 0.9),
      glass: new THREE.MeshStandardMaterial({
        color: 0x78909b,
        transparent: true,
        opacity: 0.3,
        roughness: 0.12,
        metalness: 0.4
      }),
      light: new THREE.MeshStandardMaterial({
        color: 0xd9a85b,
        emissive: 0x9b4c16,
        emissiveIntensity: 0.7
      })
    };
  }

  mat(color, metalness, roughness) {
    return new this.THREE.MeshStandardMaterial({
      color: color,
      metalness: metalness,
      roughness: roughness
    });
  }

  addBox(x, y, z, w, h, d, material) {
    const mesh = new this.THREE.Mesh(
      new this.THREE.BoxGeometry(w, h, d),
      material
    );

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    this.group.add(mesh);
    return mesh;
  }

  addCylinder(
    x, y, z,
    radiusTop, radiusBottom,
    height, material
  ) {
    const mesh = new this.THREE.Mesh(
      new this.THREE.CylinderGeometry(
        radiusTop,
        radiusBottom,
        height,
        16
      ),
      material
    );

    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    mesh.receiveShadow = true;

    this.group.add(mesh);
    return mesh;
  }

  addSphere(x, y, z, radius, material) {
    const mesh = new this.THREE.Mesh(
      new this.THREE.SphereGeometry(radius, 18, 14),
      material
    );

    mesh.position.set(x, y, z);
    mesh.castShadow = true;

    this.group.add(mesh);
    return mesh;
  }

  addPointLight(x, y, z, color, intensity, distance) {
    const light = new this.THREE.PointLight(
      color,
      intensity,
      distance
    );

    light.position.set(x, y, z);
    this.group.add(light);
    return light;
  }

  clear() {
    if (!this.group) return;

    this.scene.remove(this.group);

    this.group.traverse((object) => {
      if (object.geometry) {
        object.geometry.dispose();
      }
    });

    this.group = null;
    this.clues = [];
  }

  createShell(theme) {
    const floor = this.mat(theme.floor, 0.15, 0.8);
    const wall = this.mat(theme.wall, 0, 0.9);
    const ceiling = this.mat(theme.ceiling, 0, 0.95);
    const trim = this.mat(0x71513a, 0.35, 0.55);

    // Main floor
    this.addBox(
      0, -0.16, 0,
      16, 0.3, 18,
      floor
    );

    // Ceiling
    this.addBox(
      0, 4.1, 0,
      16, 0.3, 18,
      ceiling
    );

    // Four walls
    this.addBox(
      0, 2, -9,
      16, 4, 0.3,
      wall
    );

    this.addBox(
      -8, 2, 0,
      0.3, 4, 18,
      wall
    );

    this.addBox(
      8, 2, 0,
      0.3, 4, 18,
      wall
    );

    this.addBox(
      0, 2, 9,
      16, 4, 0.3,
      wall
    );

    // Wall borders
    this.addBox(
      0, 0.12, -8.78,
      15.5, 0.12, 0.08,
      trim
    );

    this.addBox(
      0, 3.85, -8.78,
      15.5, 0.12, 0.08,
      trim
    );

    this.addBox(
      -7.78, 0.12, 0,
      0.08, 0.12, 17.5,
      trim
    );

    this.addBox(
      7.78, 0.12, 0,
      0.08, 0.12, 17.5,
      trim
    );

    // Main ceiling lamp
    this.addPointLight(
      0, 3.4, 0,
      theme.light, 1.5, 20
    );

    // Side lights
    this.addPointLight(
      -5.5, 2.8, -5,
      theme.light, 0.7, 10
    );

    this.addPointLight(
      5.5, 2.8, 4,
      0x9b3434, 0.5, 9
    );

    const lampMaterial = new this.THREE.MeshStandardMaterial({
      color: theme.light,
      emissive: theme.light,
      emissiveIntensity: 0.8
    });

    this.addSphere(
      0, 3.75, 0,
      0.16, lampMaterial
    );

    this.group.add(
      new this.THREE.AmbientLight(0x77716d, 0.35)
    );
  }

  createDoor(x, z, color) {
    const doorMaterial = this.mat(color, 0.05, 0.85);
    const frameMaterial = this.mat(0x191312, 0.1, 0.8);

    this.addBox(
      x, 1.45, z,
      2.0, 2.9, 0.2,
      frameMaterial
    );

    this.addBox(
      x, 1.4, z - 0.13,
      1.72, 2.65, 0.12,
      doorMaterial
    );

    this.addSphere(
      x + 0.62, 1.35, z - 0.25,
      0.065,
      this.materials.gold
    );
  }

  createWindow(x, y, z, width, height) {
    const frame = this.mat(0x241a17, 0.35, 0.7);

    this.addBox(
      x, y, z,
      width + 0.2, height + 0.2, 0.18,
      frame
    );

    this.addBox(
      x, y, z - 0.11,
      width, height, 0.04,
      this.materials.glass
    );

    this.addBox(
      x, y, z - 0.15,
      0.07, height, 0.08,
      frame
    );

    this.addBox(
      x, y, z - 0.15,
      width, 0.07, 0.08,
      frame
    );
  }

  createTable(x, z, width, depth, height) {
    const wood = this.materials.wood;

    this.addBox(
      x, height, z,
      width, 0.16, depth,
      wood
    );

    const positions = [
      [-width / 2 + 0.12, -depth / 2 + 0.12],
      [width / 2 - 0.12, -depth / 2 + 0.12],
      [-width / 2 + 0.12, depth / 2 - 0.12],
      [width / 2 - 0.12, depth / 2 - 0.12]
    ];

    positions.forEach((pos) => {
      this.addBox(
        x + pos[0],
        height / 2,
        z + pos[1],
        0.13,
        height,
        0.13,
        wood
      );
    });
  }

  createShelf(x, z, width, height) {
    this.addBox(
      x, height / 2, z,
      width, height, 0.22,
      this.materials.dark
    );

    for (let i = 1; i <= 3; i++) {
      this.addBox(
        x, i * height / 4, z - 0.14,
        width, 0.09, 0.38,
        this.materials.wood
      );
    }

    const colors = [
      0x5c2927,
      0x31403b,
      0x80613c,
      0x38304a,
      0x77705d
    ];

    for (let i = 0; i < 5; i++) {
      this.addBox(
        x - width / 2 + 0.3 + i * 0.32,
        height * 0.27,
        z - 0.22,
        0.23,
        0.55 + (i % 2) * 0.15,
        0.16,
        this.mat(colors[i], 0.05, 0.8)
      );
    }
  }

  addClue(index, name, description, x, z, type) {
    const T = this.THREE;
    const clue = new T.Group();

    const gold = this.materials.gold;
    const red = this.materials.red;
    const metal = this.materials.metal;
    const wood = this.materials.wood;

    if (type === "paper") {
      const paper = new T.Mesh(
        new T.BoxGeometry(0.42, 0.025, 0.32),
        this.mat(0xd0c2a3, 0, 0.9)
      );

      paper.rotation.y = 0.2;
      clue.add(paper);

      for (let i = 0; i < 3; i++) {
        const line = new T.Mesh(
          new T.BoxGeometry(0.28, 0.008, 0.009),
          red
        );

        line.position.set(
          0, 0.02, -0.07 + i * 0.065
        );

        clue.add(line);
      }

    } else if (type === "key") {
      const ring = new T.Mesh(
        new T.TorusGeometry(0.12, 0.035, 8, 18),
        gold
      );

      ring.rotation.x = Math.PI / 2;
      clue.add(ring);

      const shaft = new T.Mesh(
        new T.BoxGeometry(0.32, 0.045, 0.045),
        metal
      );

      shaft.position.x = 0.2;
      clue.add(shaft);

      const tooth = new T.Mesh(
        new T.BoxGeometry(0.07, 0.1, 0.045),
        metal
      );

      tooth.position.set(0.3, -0.05, 0);
      clue.add(tooth);

    } else if (type === "glass") {
      const shard = new T.Mesh(
        new T.OctahedronGeometry(0.18, 0),
        this.mat(0x9ab4bd, 0.3, 0.12)
      );

      shard.scale.set(1.2, 0.5, 0.8);
      clue.add(shard);

    } else if (type === "file") {
      const folder = new T.Mesh(
        new T.BoxGeometry(0.34, 0.045, 0.42),
        red
      );

      clue.add(folder);

      const tab = new T.Mesh(
        new T.BoxGeometry(0.13, 0.04, 0.09),
        gold
      );

      tab.position.set(-0.1, 0.035, -0.2);
      clue.add(tab);

    } else if (type === "vial") {
      const bottle = new T.Mesh(
        new T.CylinderGeometry(0.09, 0.11, 0.32, 12),
        this.materials.glass
      );

      clue.add(bottle);

      const cap = new T.Mesh(
        new T.CylinderGeometry(0.055, 0.055, 0.07, 12),
        red
      );

      cap.position.y = 0.19;
      clue.add(cap);

    } else if (type === "metal") {
      const object = new T.Mesh(
        new T.BoxGeometry(0.34, 0.07, 0.25),
        metal
      );

      clue.add(object);

    } else {
      const object = new T.Mesh(
        new T.BoxGeometry(0.28, 0.18, 0.22),
        wood
      );

      clue.add(object);

      const detail = new T.Mesh(
        new T.BoxGeometry(0.12, 0.03, 0.025),
        gold
      );

      detail.position.z = -0.12;
      clue.add(detail);
    }

    clue.position.set(x, 0.18, z);

    clue.userData.isMysteryClue = true;
    clue.userData.clueId = index;
    clue.userData.clueName = name;
    clue.userData.description = description;
    clue.userData.inspected = false;

    // Connection to existing evidence system
    clue.userData.mysteryverse = {
      interactive: true,
      evidence: true,
      evidenceId: "room_clue_" + index,
      name: name,
      description: description,
      inspected: false
    };

    const glow = new T.PointLight(
      0xc28c4c,
      0.4,
      2.2
    );

    glow.position.set(0, 0.45, 0);
    clue.add(glow);

    this.group.add(clue);
    this.clues.push(clue);

    return clue;
  }

 
  createMansion() {
    const wood = this.materials.wood;
    const dark = this.materials.dark;
    const red = this.materials.red;
    const gold = this.materials.gold;

    // Grand mansion entrance
    this.createDoor(0, -8.7, 0x49251d);

    // Large windows
    this.createWindow(-5.2, 2.2, -8.72, 2.0, 1.8);
    this.createWindow(5.2, 2.2, -8.72, 2.0, 1.8);

    // Central carpet
    this.addBox(
      0, 0.015, 0,
      5.5, 0.035, 8,
      this.mat(0x682a2d, 0, 0.95)
    );

    // Decorative carpet border
    this.addBox(0, 0.04, -3.85, 5.5, 0.025, 0.12, gold);
    this.addBox(0, 0.04, 3.85, 5.5, 0.025, 0.12, gold);
    this.addBox(-2.65, 0.04, 0, 0.12, 0.025, 7.7, gold);
    this.addBox(2.65, 0.04, 0, 0.12, 0.025, 7.7, gold);

    // Left antique sofa
    this.addBox(-5.5, 0.65, 1, 2.8, 0.35, 1.2, wood);
    this.addBox(-5.5, 1.05, 1.45, 2.8, 0.75, 0.2, red);
    this.addBox(-6.8, 0.9, 1, 0.25, 0.7, 1.2, gold);
    this.addBox(-4.2, 0.9, 1, 0.25, 0.7, 1.2, gold);

    // Right sofa
    this.addBox(5.5, 0.65, 1, 2.8, 0.35, 1.2, wood);
    this.addBox(5.5, 1.05, 1.45, 2.8, 0.75, 0.2, red);
    this.addBox(4.2, 0.9, 1, 0.25, 0.7, 1.2, gold);
    this.addBox(6.8, 0.9, 1, 0.25, 0.7, 1.2, gold);

    // Center table
    this.createTable(0, 0, 2.2, 1.4, 0.8);

    // Fireplace
    this.addBox(0, 1.35, -8.45, 3.1, 2.7, 0.35, dark);
    this.addBox(0, 0.65, -8.18, 1.7, 0.9, 0.1, red);
    this.addBox(0, 1.85, -8.2, 2.2, 0.15, 0.15, gold);

    // Fireplace glow
    this.addPointLight(0, 1.2, -7.8, 0xff5427, 1.1, 5);

    // Wall paintings
    this.addBox(-7.7, 2.4, -2.5, 0.12, 1.5, 1.8, gold);
    this.addBox(-7.61, 2.4, -2.5, 0.06, 1.25, 1.55, red);

    this.addBox(7.7, 2.4, -2.5, 0.12, 1.5, 1.8, gold);
    this.addBox(7.61, 2.4, -2.5, 0.06, 1.25, 1.55, dark);

    // Side cabinets
    this.addBox(-7, 0.75, 5.5, 1.5, 1.5, 1.0, wood);
    this.addBox(7, 0.75, 5.5, 1.5, 1.5, 1.0, wood);

    // Decorative pillars
    [-6.8, 6.8].forEach((x) => {
      this.addCylinder(x, 1.8, -6.5, 0.35, 0.45, 3.6, gold);
      this.addCylinder(x, 3.65, -6.5, 0.55, 0.55, 0.18, wood);
      this.addCylinder(x, 0.15, -6.5, 0.55, 0.55, 0.18, wood);
    });

    // Six investigation clues
    this.addClue(0, "Torn Letter", "A torn personal letter lies near the sofa.", -5.5, 1, "paper");
    this.addClue(1, "Old Key", "An old brass key is hidden near the fireplace.", 0, -7.5, "key");
    this.addClue(2, "Broken Glass", "Broken glass suggests a struggle.", 5.5, 1, "glass");
    this.addClue(3, "Secret File", "A confidential file is inside the cabinet area.", -7, 5.5, "file");
    this.addClue(4, "Strange Vial", "A small vial was left beside the table.", 1.5, 0, "vial");
    this.addClue(5, "Metal Fragment", "A damaged metal fragment is near the entrance.", 0, 7.2, "metal");
  }

  createMuseum() {
    const stone = this.materials.stone;
    const gold = this.materials.gold;
    const dark = this.materials.dark;

    // Museum entrance
    this.createDoor(0, -8.7, 0x302a28);

    // Exhibition carpet
    this.addBox(
      0, 0.02, 0,
      4.5, 0.035, 12,
      this.mat(0x292a30, 0, 0.95)
    );

    // Central painting display
    this.addBox(0, 2.0, -7.1, 3.2, 2.6, 0.3, gold);
    this.addBox(0, 2.0, -6.9, 2.8, 2.2, 0.08, dark);

    // Display pedestal
    this.addBox(0, 0.6, -4.2, 2.2, 1.2, 1.5, stone);
    this.addBox(0, 1.25, -4.2, 2.4, 0.12, 1.7, gold);

    // Side painting displays
    [-5.8, 5.8].forEach((x) => {
      this.addBox(x, 2.3, -5.8, 0.18, 2.2, 1.8, gold);
      this.addBox(x, 2.3, -5.68, 0.08, 1.85, 1.45, dark);

      this.addBox(x, 2.3, 0, 0.18, 2.2, 1.8, gold);
      this.addBox(x, 2.3, 0.12, 0.08, 1.85, 1.45, stone);
    });

    // Glass display cases
    [-4.5, 4.5].forEach((x) => {
      this.addBox(x, 0.65, 3.8, 2.0, 0.18, 1.8, gold);
      this.addBox(x, 1.4, 3.8, 1.85, 1.3, 1.65, this.materials.glass);
      this.addBox(x, 2.1, 3.8, 1.9, 0.08, 1.7, gold);
    });

    // Museum information desk
    this.createTable(0, 6, 3.8, 1.3, 1.0);

    // Stone pillars
    [-6.8, -2.4, 2.4, 6.8].forEach((x) => {
      this.addBox(x, 1.8, -1.5, 0.5, 3.6, 0.5, stone);
      this.addBox(x, 3.7, -1.5, 0.8, 0.2, 0.8, gold);
    });

    // Museum ceiling lights
    [-5, 0, 5].forEach((x) => {
      this.addBox(x, 3.85, -1, 1.3, 0.1, 0.5, gold);
      this.addPointLight(x, 3.2, -1, 0xffd69b, 0.8, 7);
    });

    // Six investigation clues
    this.addClue(0, "Display Dust", "The display pedestal has a disturbed dust pattern.", 0, -4.2, "paper");
    this.addClue(1, "Security Key", "A security key was left near the information desk.", 0, 6, "key");
    this.addClue(2, "Glass Fragment", "A small fragment lies beside a display case.", -4.5, 3.8, "glass");
    this.addClue(3, "Visitor Record", "A visitor record contains a suspicious entry.", 4.5, 3.8, "file");
    this.addClue(4, "Chemical Trace", "An unusual liquid was found near the painting.", 5.8, 0, "vial");
    this.addClue(5, "Metal Clip", "A metal clip was found below the main display.", 0, 7.2, "metal");
  }

  createTrain() {
    const metal = this.materials.metal;
    const wood = this.materials.wood;
    const blue = this.materials.blue;

    // Train carriage floor
    this.addBox(
      0, 0.02, 0,
      13.5, 0.06, 16,
      this.mat(0x292b2c, 0.4, 0.65)
    );

    // Passenger windows
    [-6, -2, 2, 6].forEach((z) => {
      this.createWindow(-7.7, 2.3, z, 1.8, 1.3);
      this.createWindow(7.7, 2.3, z, 1.8, 1.3);
    });

    // Luggage racks
    this.addBox(-6.4, 3.15, 0, 1.1, 0.12, 12, metal);
    this.addBox(6.4, 3.15, 0, 1.1, 0.12, 12, metal);

    // Passenger seats
    for (let z = -5; z <= 5; z += 3.3) {
      [-4.7, 4.7].forEach((x) => {
        this.addBox(x, 0.55, z, 2.0, 0.25, 1.8, wood);
        this.addBox(x, 1.15, z - 0.65, 2.0, 1.1, 0.25, blue);
        this.addBox(x, 0.9, z, 1.8, 0.18, 1.5, blue);
      });
    }

    // Central aisle
    this.addBox(
      0, 0.06, 0,
      2.2, 0.04, 15,
      this.mat(0x45413a, 0.2, 0.8)
    );

    // Overhead lights
    for (let z = -6; z <= 6; z += 3) {
      this.addBox(0, 3.8, z, 1.3, 0.1, 0.4, this.materials.light);
      this.addPointLight(0, 3.3, z, 0xc3ddff, 0.8, 6);
    }

    // Luggage
    this.addBox(-6.3, 3.5, -4, 1.0, 0.55, 1.0, this.materials.red);
    this.addBox(6.3, 3.5, 4, 1.0, 0.55, 1.0, wood);

    // Train doors
    this.createDoor(-6.8, -8.7, 0x263c48);
    this.createDoor(6.8, -8.7, 0x263c48);

    // Six investigation clues
    this.addClue(0, "Lost Ticket", "A passenger ticket was dropped beside a seat.", -4.7, -5, "paper");
    this.addClue(1, "Compartment Key", "A compartment key was left in the aisle.", 0, 0, "key");
    this.addClue(2, "Broken Window Glass", "A broken glass fragment is near the window.", 7.7, -2, "glass");
    this.addClue(3, "Passenger File", "A confidential passenger file is missing pages.", 4.7, 3.3, "file");
    this.addClue(4, "Medicine Bottle", "A medicine bottle was found under a seat.", -4.7, 1.6, "vial");
    this.addClue(5, "Metal Latch", "A damaged luggage latch was found near the door.", 6.3, 7, "metal");
  }

  createLaboratory() {
    const metal = this.materials.metal;
    const glass = this.materials.glass;
    const blue = this.materials.blue;

    // Laboratory work benches
    this.createTable(-5, -4, 3.2, 1.5, 1.0);
    this.createTable(5, -4, 3.2, 1.5, 1.0);
    this.createTable(-5, 4, 3.2, 1.5, 1.0);
    this.createTable(5, 4, 3.2, 1.5, 1.0);

    // Main central examination table
    this.addBox(0, 0.85, 0, 4.0, 0.18, 2.4, metal);
    this.addBox(0, 0.45, 0, 3.7, 0.7, 2.1, blue);

    // Cabinets
    this.addBox(-7, 1.25, -5.8, 1.4, 2.5, 1.2, metal);
    this.addBox(7, 1.25, -5.8, 1.4, 2.5, 1.2, metal);

    // Glass storage units
    this.addBox(-7, 2.1, 0, 1.2, 2.7, 1.0, glass);
    this.addBox(7, 2.1, 0, 1.2, 2.7, 1.0, glass);

    // Scientific screens
    [-5, 5].forEach((x) => {
      this.addBox(x, 2.5, -5.1, 1.7, 1.1, 0.12, this.materials.dark);
      this.addBox(x, 2.5, -5.0, 1.45, 0.85, 0.04, blue);
    });

    // Lab machines
    this.addBox(-5, 1.2, 6.5, 1.5, 2.4, 1.4, metal);
    this.addBox(5, 1.2, 6.5, 1.5, 2.4, 1.4, metal);

    // Machine indicator lights
    for (let i = 0; i < 3; i++) {
      this.addSphere(
        -5.35 + i * 0.35,
        1.7,
        5.75,
        0.09,
        this.materials.light
      );

      this.addSphere(
        4.65 + i * 0.35,
        1.7,
        5.75,
        0.09,
        this.materials.red
      );
    }

    // Laboratory overhead lighting
    [-5, 0, 5].forEach((x) => {
      this.addBox(x, 3.85, 0, 1.6, 0.08, 0.5, blue);
      this.addPointLight(x, 3.2, 0, 0x7ed9e8, 0.85, 8);
    });

    // Emergency warning lamp
    this.addBox(0, 3.6, -8.2, 0.8, 0.25, 0.25, this.materials.red);
    this.addPointLight(0, 3.1, -7.8, 0xff3333, 0.7, 5);

    // Six investigation clues
    this.addClue(0, "Chemical Sample", "An unidentified chemical sample was left on the bench.", -5, -4, "vial");
    this.addClue(1, "Research Notes", "Research notes contain an altered experiment result.", 5, -4, "paper");
    this.addClue(2, "Access Key", "A laboratory access key was found near the central table.", 0, 0, "key");
    this.addClue(3, "Confidential Report", "A confidential laboratory report is hidden near storage.", -7, 0, "file");
    this.addClue(4, "Broken Test Tube", "A broken test tube suggests a recent experiment.", 5, 4, "glass");
    this.addClue(5, "Damaged Machine Part", "A metal component has been removed from a machine.", 5, 6.5, "metal");
  }


  createOffice() {
    const wood = this.materials.wood;
    const metal = this.materials.metal;
    const glass = this.materials.glass;
    const dark = this.materials.dark;

    // Main executive desk
    this.createTable(0, -4.5, 4.2, 2.0, 1.0);

    // Executive chair
    this.addBox(0, 0.65, -6.5, 1.1, 0.3, 1.0, dark);
    this.addBox(0, 1.35, -6.9, 1.1, 1.2, 0.22, wood);

    // Computer monitor
    this.addBox(0, 1.7, -4.5, 1.3, 0.85, 0.12, dark);
    this.addBox(0, 1.7, -4.42, 1.12, 0.66, 0.025, this.materials.blue);

    // Keyboard
    this.addBox(0, 1.12, -3.8, 0.9, 0.04, 0.3, metal);

    // Side desks
    this.createTable(-5.2, 1.5, 2.8, 1.5, 0.9);
    this.createTable(5.2, 1.5, 2.8, 1.5, 0.9);

    // Office chairs
    [-5.2, 5.2].forEach((x) => {
      this.addBox(x, 0.55, 3.1, 0.9, 0.2, 0.9, dark);
      this.addBox(x, 1.05, 3.5, 0.9, 0.9, 0.2, wood);
    });

    // Glass meeting partition
    this.addBox(-3.4, 1.8, -1.5, 0.08, 3.5, 6.5, glass);
    this.addBox(3.4, 1.8, -1.5, 0.08, 3.5, 6.5, glass);

    // Filing cabinets
    [-6.5, 6.5].forEach((x) => {
      this.addBox(x, 1.2, -5.8, 1.2, 2.4, 1.2, metal);

      for (let y = 0.55; y <= 1.8; y += 0.62) {
        this.addBox(x, y, -5.16, 0.95, 0.38, 0.08, dark);
        this.addSphere(x + 0.35, y, -5.08, 0.045, this.materials.gold);
      }
    });

    // Wall clock
    this.addCylinder(
      0, 2.8, -8.72,
      0.55, 0.55, 0.12,
      this.materials.gold
    );

    this.addBox(0, 2.8, -8.62, 0.05, 0.36, 0.04, dark);
    this.addBox(0.12, 2.8, -8.62, 0.25, 0.045, 0.04, dark);

    // Office windows
    this.createWindow(-7.7, 2.4, -2, 1.5, 1.8);
    this.createWindow(7.7, 2.4, -2, 1.5, 1.8);

    // Ceiling lights
    [-5, 0, 5].forEach((x) => {
      this.addBox(x, 3.85, 2, 1.4, 0.08, 0.4, this.materials.light);
      this.addPointLight(x, 3.2, 2, 0xffd29a, 0.7, 7);
    });

    // Six investigation clues
    this.addClue(0, "Confidential Proposal", "A confidential proposal was left on the executive desk.", 0, -4.5, "file");
    this.addClue(1, "Access Card", "An office access card was found near the meeting area.", -5.2, 1.5, "key");
    this.addClue(2, "Broken Glass", "A glass fragment lies near the partition.", 3.4, -1.5, "glass");
    this.addClue(3, "Altered Document", "A document contains suspicious edits.", 6.5, -5.8, "paper");
    this.addClue(4, "Unknown Chemical", "An unknown substance was found near a desk.", 5.2, 1.5, "vial");
    this.addClue(5, "Damaged USB", "A damaged metal USB casing was found under the desk.", 0, -2.5, "metal");
  }

  createForest() {
    const wood = this.materials.wood;
    const stone = this.materials.stone;
    const green = this.mat(0x253b25, 0, 0.95);

    // Forest floor patches
    for (let i = 0; i < 12; i++) {
      const x = -6.5 + (i % 4) * 4.3;
      const z = -7 + Math.floor(i / 4) * 6.5;

      this.addCylinder(
        x, 0.02, z,
        1.4, 1.4, 0.04,
        green
      );
    }

    // Trees around the room
    const treePositions = [
      [-7, -6], [-7, 0], [-7, 6],
      [7, -6], [7, 0], [7, 6],
      [-4, -8], [4, -8],
      [-4, 8], [4, 8]
    ];

    treePositions.forEach((pos, index) => {
      this.addCylinder(
        pos[0], 1.5, pos[1],
        0.25, 0.45, 3,
        wood
      );

      const crown = this.addSphere(
        pos[0], 3.1, pos[1],
        1.1,
        green
      );

      crown.scale.set(1.2, 1.3, 1.2);

      if (index % 2 === 0) {
        this.addSphere(
          pos[0] + 0.4, 2.7, pos[1],
          0.65,
          this.mat(0x314d2b, 0, 0.9)
        );
      }
    });

    // Small abandoned cabin
    this.addBox(0, 1.35, -6.5, 4.5, 2.7, 3.5, wood);
    this.createDoor(0, -4.72, 0x30201a);

    // Cabin roof
    this.addBox(-1.2, 3.0, -6.5, 2.5, 0.2, 4.0, darken(wood));
    this.addBox(1.2, 3.0, -6.5, 2.5, 0.2, 4.0, darken(wood));

    // Cabin window
    this.createWindow(-1.5, 1.9, -4.72, 0.8, 0.8);

    // Broken wooden bench
    this.addBox(-4.5, 0.55, 2.5, 2.3, 0.15, 0.6, wood);
    this.addBox(-4.5, 0.28, 2.5, 0.12, 0.6, 0.12, wood);
    this.addBox(-3.7, 0.28, 2.5, 0.12, 0.6, 0.12, wood);

    // Stone path
    for (let i = 0; i < 5; i++) {
      this.addBox(
        0, 0.04, 1 + i * 1.25,
        1.5, 0.08, 0.8,
        stone
      );
    }

    // Forest lanterns
    [-5.5, 5.5].forEach((x) => {
      this.addBox(x, 1.3, 0, 0.18, 2.6, 0.18, wood);
      this.addSphere(x, 2.7, 0, 0.2, this.materials.light);
      this.addPointLight(x, 2.6, 0, 0xffbd65, 0.7, 6);
    });

    // Six investigation clues
    this.addClue(0, "Footprint", "Fresh footprints lead towards the cabin.", -1.5, 1.5, "metal");
    this.addClue(1, "Cabin Note", "A handwritten note was found near the cabin.", 0, -6.5, "paper");
    this.addClue(2, "Rusty Key", "A rusty key lies beside the broken bench.", -4.5, 2.5, "key");
    this.addClue(3, "Broken Glass", "A glass fragment was found near the window.", -1.5, -4.7, "glass");
    this.addClue(4, "Medicine Bottle", "A bottle was left beside the forest path.", 5.5, 0, "vial");
    this.addClue(5, "Metal Badge", "A damaged badge was found near the trees.", 0, 7.2, "metal");
  }

  createTemple() {
    const stone = this.materials.stone;
    const gold = this.materials.gold;
    const dark = this.materials.dark;

    // Temple entrance
    this.createDoor(0, -8.7, 0x493421);

    // Central ceremonial carpet
    this.addBox(
      0, 0.025, 0,
      3.2, 0.04, 12,
      this.mat(0x593127, 0, 0.95)
    );

    // Stone pillars
    [-6, -2.2, 2.2, 6].forEach((x) => {
      [-5, 0, 5].forEach((z) => {
        this.addCylinder(
          x, 1.8, z,
          0.38, 0.48, 3.6,
          stone
        );

        this.addCylinder(
          x, 3.65, z,
          0.58, 0.58, 0.2,
          gold
        );

        this.addCylinder(
          x, 0.12, z,
          0.58, 0.58, 0.2,
          gold
        );
      });
    });

    // Main altar
    this.addBox(0, 0.65, -5.5, 3.2, 1.3, 2.0, stone);
    this.addBox(0, 1.35, -5.5, 3.5, 0.15, 2.2, gold);

    // Sacred statue
    this.addCylinder(
      0, 2.1, -5.5,
      0.45, 0.5, 1.3,
      gold
    );

    this.addSphere(
      0, 2.95, -5.5,
      0.42,
      gold
    );

    // Wall carvings
    [-7.7, 7.7].forEach((x) => {
      for (let z = -5; z <= 5; z += 3) {
        this.addBox(
          x, 2, z,
          0.12, 1.5, 1.1,
          gold
        );
      }
    });

    // Stone offering tables
    this.addBox(-5, 0.6, 6, 1.8, 1.2, 1.2, stone);
    this.addBox(5, 0.6, 6, 1.8, 1.2, 1.2, stone);

    // Oil lamps
    [-5.5, 5.5].forEach((x) => {
      this.addSphere(
        x, 1.35, 6,
        0.18,
        this.materials.light
      );

      this.addPointLight(
        x, 1.5, 6,
        0xffa63d, 0.8, 5
      );
    });

    // Hanging temple bells
    [-3, 3].forEach((x) => {
      this.addCylinder(
        x, 3.2, -1,
        0.22, 0.32, 0.45,
        gold
      );

      this.addCylinder(
        x, 2.85, -1,
        0.06, 0.06, 0.3,
        dark
      );
    });

    // Six investigation clues
    this.addClue(0, "Ancient Scroll", "An ancient scroll contains a hidden inscription.", 0, -5.5, "paper");
    this.addClue(1, "Temple Key", "A ceremonial key was found beside the altar.", -5, 6, "key");
    this.addClue(2, "Broken Relic", "A broken relic was found near the statue.", 0, -3, "glass");
    this.addClue(3, "Priest Record", "A priest's record contains a missing passage.", 5, 6, "file");
    this.addClue(4, "Sacred Oil", "A small vial of oil was left near a lamp.", -5.5, 6, "vial");
    this.addClue(5, "Metal Ornament", "A metal ornament appears to have been removed.", 3, -1, "metal");
  }

  createBunker() {
    this.createShell("bunker");

    const metal = this.materials.dark;
    const steel = this.materials.wall;
    const red = new this.THREE.MeshStandardMaterial({
      color: 0x8b2525,
      metalness: 0.55,
      roughness: 0.45
    });

    this.addBox(0, 0.2, 0, 10, 0.4, 12, metal);
    this.addBox(0, 5.2, 0, 16, 0.35, 18, metal);

    for (let i = -1; i <= 1; i++) {
      this.addBox(i * 4, 2.5, -8.7, 0.25, 4.5, 0.3, steel);
      this.addBox(i * 4, 2.5, 8.7, 0.25, 4.5, 0.3, steel);
    }

    this.addDoor(0, -8.65, red);
    this.addBox(-6.8, 2.5, 0, 0.3, 4.5, 17, steel);
    this.addBox(6.8, 2.5, 0, 0.3, 4.5, 17, steel);

    this.addBox(0, 1.1, -3, 4, 1.6, 1.8, metal);
    this.addBox(0, 2.05, -3, 3.5, 0.08, 1.4, red);

    this.addBox(-4.5, 1.4, 2, 1.6, 2.4, 1.2, steel);
    this.addBox(4.5, 1.4, 2, 1.6, 2.4, 1.2, steel);

    this.addBox(-3.5, 3.2, -6, 2.5, 0.12, 0.5, red);
    this.addBox(3.5, 3.2, -6, 2.5, 0.12, 0.5, red);

    this.addPointLight(0xff3333, 1.2, -4, 3.8, -5);
    this.addPointLight(0x66aaff, 0.8, 4, 3.8, 4);

    this.addClue(0, "Emergency Log", "An emergency entry was recorded in the bunker log.", -3, -5, "paper");
    this.addClue(1, "Damaged Keycard", "A damaged access card was left near the control desk.", 2, -3, "card");
    this.addClue(2, "Power Cable", "A disconnected cable suggests the power was interrupted.", -4, 1, "tool");
    this.addClue(3, "Security Recording", "A security recording contains an unexplained gap.", 4, 2, "screen");
    this.addClue(4, "Medical Kit", "The medical kit has been opened recently.", 0, 5, "box");
    this.addClue(5, "Hidden Compartment", "A concealed compartment contains a suspicious object.", 0, -7, "box");
  }

  createHospital() {
    this.createShell("hospital");

    const white = new this.THREE.MeshStandardMaterial({
      color: 0xdce8e9,
      roughness: 0.8
    });
    const blue = new this.THREE.MeshStandardMaterial({
      color: 0x4b9aa8,
      roughness: 0.65
    });
    const grey = this.materials.dark;

    this.addBox(0, 0.15, 0, 12, 0.3, 14, white);
    this.addBox(0, 5.1, 0, 16, 0.3, 18, white);

    this.addDoor(0, -8.65, blue);

    this.addBox(-6.8, 2.5, 0, 0.3, 4.5, 17, white);
    this.addBox(6.8, 2.5, 0, 0.3, 4.5, 17, white);

    for (let i = 0; i < 3; i++) {
      const z = -5 + i * 5;

      this.addBox(-4.2, 0.9, z, 2.8, 0.25, 3.2, grey);
      this.addBox(-4.2, 1.25, z, 2.6, 0.5, 3, white);
      this.addBox(-4.2, 1.65, z, 2.4, 0.15, 2.8, blue);

      this.addBox(4.2, 1.1, z, 2.5, 2.1, 0.5, white);
      this.addBox(4.2, 2.25, z, 2.4, 0.08, 0.4, blue);
    }

    this.addBox(0, 1.1, -2, 2.5, 1.5, 1.5, blue);
    this.addBox(0, 1.9, -2, 2.2, 0.08, 1.2, white);

    this.addBox(-6.4, 2.5, -5, 0.12, 3.5, 0.12, blue);
    this.addBox(6.4, 2.5, -5, 0.12, 3.5, 0.12, blue);

    this.addPointLight(0xc9f4ff, 1.1, 0, 4.5, 0);
    this.addPointLight(0xffffff, 0.7, -4, 3.8, -5);
    this.addPointLight(0xffffff, 0.7, 4, 3.8, 5);

    this.addClue(0, "Patient File", "A patient file contains an unusual handwritten note.", -4, -5, "paper");
    this.addClue(1, "Broken Syringe Case", "The case was opened and left beside the bed.", 4, -5, "box");
    this.addClue(2, "Medicine Bottle", "The medicine label does not match the patient record.", -4, 0, "bottle");
    this.addClue(3, "Nurse Schedule", "A handwritten change appears on the duty schedule.", 4, 0, "paper");
    this.addClue(4, "Lost ID Card", "An identity card was found beneath the counter.", 0, -2, "card");
    this.addClue(5, "Blood Report", "A report contains a suspiciously altered result.", 0, 5, "paper");
  }

  createPrison() {
    this.createShell("prison");

    const bars = new this.THREE.MeshStandardMaterial({
      color: 0x65727b,
      metalness: 0.85,
      roughness: 0.3
    });

    const concrete = this.materials.wall;
    const dark = this.materials.dark;

    this.addBox(0, 0.15, 0, 12, 0.3, 14, dark);
    this.addBox(0, 5.1, 0, 16, 0.3, 18, concrete);

    this.addDoor(0, -8.65, bars);

    this.addBox(-6.8, 2.5, 0, 0.3, 4.5, 17, concrete);
    this.addBox(6.8, 2.5, 0, 0.3, 4.5, 17, concrete);

    for (let i = -1; i <= 1; i++) {
      const z = i * 5;

      this.addBox(-4.5, 2.5, z, 0.18, 4.5, 0.18, bars);
      this.addBox(-2.2, 2.5, z, 0.18, 4.5, 0.18, bars);
      this.addBox(2.2, 2.5, z, 0.18, 4.5, 0.18, bars);
      this.addBox(4.5, 2.5, z, 0.18, 4.5, 0.18, bars);
    }

    for (let i = 0; i < 9; i++) {
      this.addBox(-4.5 + i * 1.12, 2.5, -7.8, 0.08, 4.5, 0.08, bars);
    }

    this.addBox(-4.2, 0.8, -3, 2.2, 1.2, 3.5, dark);
    this.addBox(4.2, 0.8, 3, 2.2, 1.2, 3.5, dark);

    this.addBox(0, 1.3, 4, 3.5, 0.25, 1.5, bars);
    this.addBox(0, 2.2, 4, 3.5, 0.12, 0.12, bars);

    this.addPointLight(0xffd18a, 0.9, 0, 4, -4);
    this.addPointLight(0x9bb8d0, 0.6, 0, 3.8, 5);

    this.addClue(0, "Prison Register", "The register contains an entry written in a different hand.", -4, -5, "paper");
    this.addClue(1, "Bent Cell Bar", "One of the bars has been recently damaged.", 4, -5, "tool");
    this.addClue(2, "Hidden Note", "A folded note was concealed near the sleeping area.", -4, 1, "paper");
    this.addClue(3, "Guard Key", "A guard key was left in an unusual location.", 4, 1, "key");
    this.addClue(4, "Scratched Wall", "The wall contains a sequence of marks.", 0, 5, "tool");
    this.addClue(5, "Escape Map", "A rough map suggests a hidden route.", 0, -7, "paper");
  }

  setLevel(levelId) {
    this.clear();

    const creators = {
      mansion: this.createMansion,
      museum: this.createMuseum,
      train: this.createTrain,
      laboratory: this.createLaboratory,
      office: this.createOffice,
      forest: this.createForest,
      temple: this.createTemple,
      bunker: this.createBunker,
      hospital: this.createHospital,
      prison: this.createPrison
    };

    const create = creators[levelId] || this.createMansion;
    create.call(this);

    this.currentLevel = levelId;
    this.createRoomAtmosphere();
    this.update(0);

    return true;
  }

  createRoomAtmosphere() {
    const THREE = this.THREE;

    this.scene.background = new THREE.Color(0x111722);

    if (this.scene.fog) {
      this.scene.fog.density = 0.018;
    } else {
      this.scene.fog = new THREE.FogExp2(0x111722, 0.018);
    }

    if (this.renderer) {
      this.renderer.setClearColor(0x111722, 1);
      this.renderer.shadowMap.enabled = true;
      this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    }

    if (this.camera) {
      this.camera.position.set(0, 2.2, 7);
      this.camera.lookAt(0, 1.4, 0);
    }
  }

  update(delta) {
    if (!this.clues) return;

    const time = Date.now() * 0.001;

    this.clues.forEach((clue, index) => {
      if (!clue || !clue.visible) return;

      const pulse = 1 + Math.sin(time * 2.2 + index) * 0.035;
      clue.scale.set(pulse, pulse, pulse);

      if (clue.userData && clue.userData.mysteryverse) {
        clue.userData.mysteryverse.pulse = pulse;
      }
    });
  }

  getClues() {
    return this.clues || [];
  }

  dispose() {
    this.clear();
  }
}

function darken(material) {
  return material;
}

global.MysteryRoomEnvironments = MysteryRoomEnvironments;

})(window);