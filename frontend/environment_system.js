(function (global) {
  "use strict";

  function MysteryEnvironmentSystem(scene, THREE) {
    this.scene = scene;
    this.THREE = THREE;
    this.group = null;
    this.currentLevel = null;
  }

  MysteryEnvironmentSystem.prototype.clear = function () {
    if (!this.group) return;
    this.scene.remove(this.group);
    this.group.traverse(function (obj) {
      if (obj.geometry) obj.geometry.dispose();
      if (obj.material) {
        if (Array.isArray(obj.material)) {
          obj.material.forEach(function (m) { m.dispose(); });
        } else {
          obj.material.dispose();
        }
      }
    });
    this.group = null;
  };

  MysteryEnvironmentSystem.prototype.setLevel = function (levelId) {
    var THREE = this.THREE;
    this.clear();
    this.currentLevel = levelId || "mansion";
    this.group = new THREE.Group();
    this.group.name = "MYSTERY_ENVIRONMENT";

    var themes = {
      mansion: {
        wall: 0x3a2222, floor: 0x2a1a18, accent: 0x8a4040,
        fog: 0x140c0c, light: 0xff6655, label: "MANSION"
      },
      museum: {
        wall: 0x2e2a22, floor: 0x3a3228, accent: 0xc2a05a,
        fog: 0x12100c, light: 0xffd27a, label: "MUSEUM"
      },
      train: {
        wall: 0x22262e, floor: 0x2a2e36, accent: 0x5a7a9a,
        fog: 0x0c1014, light: 0x88aacc, label: "TRAIN"
      },
      office: {
        wall: 0x243038, floor: 0x2a343c, accent: 0x4a90b0,
        fog: 0x0c1216, light: 0x66ccee, label: "OFFICE"
      },
      laboratory: {
        wall: 0x1a2828, floor: 0x1e3030, accent: 0x3ec6b0,
        fog: 0x0a1212, light: 0x66ffcc, label: "LAB"
      },
      temple: {
        wall: 0x3a2e1e, floor: 0x2e2418, accent: 0xc49a4a,
        fog: 0x140e0a, light: 0xffcc66, label: "TEMPLE"
      },
      forest: {
        wall: 0x1a2818, floor: 0x142014, accent: 0x4a8a3a,
        fog: 0x0a1208, light: 0x88cc55, label: "FOREST"
      },
      hospital: {
        wall: 0x2a3030, floor: 0x323838, accent: 0x7ab0b0,
        fog: 0x0e1212, light: 0xaaffff, label: "HOSPITAL"
      },
      prison: {
        wall: 0x2a2a2a, floor: 0x222222, accent: 0x888888,
        fog: 0x0c0c0c, light: 0xcccccc, label: "PRISON"
      },
      bunker: {
        wall: 0x2a2418, floor: 0x221e14, accent: 0x8a6a3a,
        fog: 0x100c08, light: 0xffaa55, label: "BUNKER"
      }
    };

    var t = themes[this.currentLevel] || themes.mansion;

    // Fog + background
    if (this.scene.background && this.scene.background.setHex) {
      this.scene.background.setHex(t.fog);
    }
    if (this.scene.fog) {
      this.scene.fog.color.setHex(t.fog);
      if (this.scene.fog.density !== undefined) {
        this.scene.fog.density = 0.028;
      }
    }

    // Floor
    var floor = new THREE.Mesh(
      new THREE.PlaneGeometry(18, 20),
      new THREE.MeshStandardMaterial({
        color: t.floor, roughness: 0.92, metalness: 0.05
      })
    );
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = 0;
    this.group.add(floor);

    // Ceiling
    var ceiling = new THREE.Mesh(
      new THREE.PlaneGeometry(18, 20),
      new THREE.MeshStandardMaterial({
        color: 0x0a0808, roughness: 1, metalness: 0
      })
    );
    ceiling.rotation.x = Math.PI / 2;
    ceiling.position.y = 4.5;
    this.group.add(ceiling);

    // Walls
    var wallMat = new THREE.MeshStandardMaterial({
      color: t.wall, roughness: 0.88, metalness: 0.04
    });

    var back = new THREE.Mesh(new THREE.PlaneGeometry(18, 4.5), wallMat);
    back.position.set(0, 2.25, -10);
    this.group.add(back);

    var front = new THREE.Mesh(new THREE.PlaneGeometry(18, 4.5), wallMat.clone());
    front.rotation.y = Math.PI;
    front.position.set(0, 2.25, 8);
    this.group.add(front);

    var left = new THREE.Mesh(new THREE.PlaneGeometry(20, 4.5), wallMat.clone());
    left.rotation.y = Math.PI / 2;
    left.position.set(-9, 2.25, -1);
    this.group.add(left);

    var right = new THREE.Mesh(new THREE.PlaneGeometry(20, 4.5), wallMat.clone());
    right.rotation.y = -Math.PI / 2;
    right.position.set(9, 2.25, -1);
    this.group.add(right);

    // Accent material
    var accentMat = new THREE.MeshStandardMaterial({
      color: t.accent,
      roughness: 0.55,
      metalness: 0.25,
      emissive: t.accent,
      emissiveIntensity: 0.18
    });

    var self = this;
    function box(x, y, z, w, h, d) {
      var m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), accentMat);
      m.position.set(x, y, z);
      self.group.add(m);
      return m;
    }

    // Unique-ish layout per theme family
    if (this.currentLevel === "train") {
      // corridor benches + poles
      box(-3.5, 0.45, -2, 1.8, 0.9, 0.7);
      box(3.5, 0.45, -2, 1.8, 0.9, 0.7);
      box(-3.5, 0.45, -6, 1.8, 0.9, 0.7);
      box(3.5, 0.45, -6, 1.8, 0.9, 0.7);
      box(0, 1.5, -9.5, 8, 3, 0.4);
    } else if (this.currentLevel === "laboratory" || this.currentLevel === "hospital") {
      box(-5, 0.9, -4, 2.2, 1.8, 1.2);
      box(5, 0.9, -4, 2.2, 1.8, 1.2);
      box(0, 0.55, -7, 4, 1.1, 1.4);
      box(-6, 1.2, 1, 0.4, 2.