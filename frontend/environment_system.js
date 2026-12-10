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
        if (Array.isArray(obj.material)) obj.material.forEach(function (m) { m.dispose(); });
        else obj.material.dispose();
      }
    });
    this.group = null;
  };

  MysteryEnvironmentSystem.prototype.setLevel = function (levelId) {
    this.clear();
    this.currentLevel = levelId || "mansion";
    this.group = new this.THREE.Group();
    this.group.name = "MYSTERY_ENVIRONMENT";

    var themes = {
      mansion:     { wall: 0x2a1818, floor: 0x1a1210, accent: 0x5c3030, fog: 0x100a09 },
      museum:      { wall: 0x1e1c18, floor: 0x2a241c, accent: 0x8a6a3a, fog: 0x12100c },
      train:       { wall: 0x1a1a1e, floor: 0x222226, accent: 0x3a4a5c, fog: 0x0c0c10 },
      office:      { wall: 0x1c1e22, floor: 0x202428, accent: 0x3a5060, fog: 0x0c1014 },
      laboratory:  { wall: 0x14181a, floor: 0x1a2224, accent: 0x2a5c58, fog: 0x0a1010 },
      temple:      { wall: 0x2a2218, floor: 0x1e1810, accent: 0x6a5030, fog: 0x120e0a },
      forest:      { wall: 0x121810, floor: 0x0e140c, accent: 0x2a4a28, fog: 0x0a1008 },
      hospital:    { wall: 0x1a1c1c, floor: 0x222424, accent: 0x4a6060, fog: 0x0e1010 },
      prison:      { wall: 0x181818, floor: 0x1c1c1c, accent: 0x404040, fog: 0x0c0c0c },
      bunker:      { wall: 0x161410, floor: 0x1a1814, accent: 0x4a3a28, fog: 0x0c0a08 }
    };

    var t = themes[this.currentLevel] || themes.mansion;
    var THREE = this.THREE;

    if (this.scene.fog && this.scene.fog.color) {
      this.scene.fog.color.setHex(t.fog);
    }
    if (this.scene.background && this.scene.background.setHex) {
      this.scene.background.setHex(t.fog);
    }

    // Floor
    var floor = new THREE.Mesh(
      new THREE.PlaneGeometry(16, 18),
      new THREE.MeshStandardMaterial({ color: t.floor, roughness: 0.9, metalness: 0.1 })
    );
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = 0;
    this.group.add(floor);

    // Ceiling
    var ceiling = new THREE.Mesh(
      new THREE.PlaneGeometry(16, 18),
      new THREE.MeshStandardMaterial({ color: 0x0a0808, roughness: 1 })
    );
    ceiling.rotation.x = Math.PI / 2;
    ceiling.position.y = 4.2;
    this.group.add(ceiling);

    // Walls
    var wallMat = new THREE.MeshStandardMaterial({ color: t.wall, roughness: 0.85, metalness: 0.05 });
    var back = new THREE.Mesh(new THREE.PlaneGeometry(16, 4.2), wallMat);
    back.position.set(0, 2.1, -9);
    this.group.add(back);

    var front = new THREE.Mesh(new THREE.PlaneGeometry(16, 4.2), wallMat.clone());
    front.position.set(0, 2.1, 7);
    front.rotation.y = Math.PI;
    this.group.add(front);

    var left = new THREE.Mesh(new THREE.PlaneGeometry(18, 4.2), wallMat.clone());
    left.position.set(-8, 2.1, -1);
    left.rotation.y = Math.PI / 2;
    this.group.add(left);

    var right = new THREE.Mesh(new THREE.PlaneGeometry(18, 4.2), wallMat.clone());
    right.position.set(8, 2.1, -1);
    right.rotation.y = -Math.PI / 2;
    this.group.add(right);

    // Accent props (simple boxes / pillars)
    var accentMat = new THREE.MeshStandardMaterial({
      color: t.accent, roughness: 0.7, metalness: 0.2, emissive: t.accent, emissiveIntensity: 0.08
    });

    function addBox(x, y, z, w, h, d) {
      var mesh = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), accentMat);
      mesh.position.set(x, y, z);
      this.group.add(mesh);
    }

    // Side pillars / furniture blocks
    addBox.call(this, -5.5, 1.0, -6, 1.2, 2.0, 0.8);
    addBox.call(this, 5.5, 1.0, -6, 1.2, 2.0, 0.8);
    addBox.call(this, -5.5, 0.6, 2, 1.4, 1.2, 1.0);
    addBox.call(this, 5.5, 0.6, 2, 1.4, 1.2, 1.0);
    addBox.call(this, 0, 0.5, -7.5, 3.5, 1.0, 0.6);

    // Center table
    addBox.call(this, 0, 0.4, -2, 2.2, 0.8, 1.2);

    // Dim point lights for atmosphere
    var p1 = new THREE.PointLight(t.accent, 0.55, 10);
    p1.position.set(-4, 2.8, -3);
    this.group.add(p1);

    var p2 = new THREE.PointLight(0x9d1720, 0.4, 9);
    p2.position.set(3.5, 2.5, -5);
    this.group.add(p2);

    this.scene.add(this.group);
    return { success: true, level: this.currentLevel, group: this.group };
  };

  global.MysteryEnvironmentSystem = MysteryEnvironmentSystem;
})(typeof window !== "undefined" ? window : this);