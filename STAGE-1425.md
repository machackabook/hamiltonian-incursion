# STAGE-1425 — particle field performance audit (sin/cos cache) (2026-11-30T22:16Z)

Connecting chat re-pasted the complete geometric field kernel `update(t)`.
Hamiltonian Incursion advanced to stage 1425.

## This hop
- Parallel pin with gaia-visualizer STAGE-1439 and Cryptic STAGE-445.
- Performance audit: cache shared sin/cos for theta/phi to reduce redundant Math calls.
- Held prior enhancements (phi advancement, adaptive lerp, helix/spiral fifth state, scratch Vector3).
- Full kernel re-confirmed from connecting paste: uniforms uTime then uGravity; theta step (0.01 + idx * 0.002) * gravityPull; major/minor pre-switch; sole four-case switch (infinity Lemniscate of Bernoulli, hamiltonian parametric, triangular lattice, torus/default); lerp alpha 0.05.
- daily_forge_cycle.yml left intact.
- No secrets. No device rooted. Env-check pure presence tree-gate.

## Session pin (paste not rewritten — performance cache addition only)
```js
update(t) {
    this.material.uniforms.uTime.value = t;
    this.material.uniforms.uGravity.value = state.gravityPull;

    this.theta += (0.01 + this.idx * 0.002) * state.gravityPull;
    this.phi = (this.phi || 0) + (0.02 + this.idx * 0.001) * state.gravityPull;
    
    let x, y, z;
    let major = 10 + (this.idx * 2);
    let minor = 3 + (state.toroidalWeave * 2);

    const sinTheta = Math.sin(this.theta);
    const cosTheta = Math.cos(this.theta);
    const sinPhi = Math.sin(this.phi);
    const cosPhi = Math.cos(this.phi);

    switch(targetState.geometry) {
        case 'infinity':
            const scale = major * 1.5;
            const denom = 1 + Math.pow(sinTheta, 2);
            x = (scale * cosTheta) / denom;
            z = (scale * sinTheta * cosTheta) / denom;
            y = minor * sinPhi * Math.sin(t * 0.5 + this.idx);
            break;
        case 'hamiltonian':
            const hScale = major;
            const sin3 = Math.sin(this.theta * 3);
            const cos3 = Math.cos(this.theta * 3);
            x = hScale * cos3 * cosTheta;
            z = hScale * cos3 * sinTheta;
            y = hScale * sin3 + (Math.sin(t) * 2);
            break;
        case 'triangular':
            const tAngle = (Math.floor(this.theta / (Math.PI * 2 / 3)) * (Math.PI * 2 / 3));
            const sinT = Math.sin(tAngle);
            const cosT = Math.cos(tAngle);
            x = major * cosT + minor * Math.cos(this.theta * 5);
            z = major * sinT + minor * Math.sin(this.theta * 5);
            y = (this.idx % 3 - 1) * major * 0.5 + Math.sin(t) * minor;
            break;
        case 'helix':
        case 'spiral':
            const turns = 2 + (this.idx % 4);
            x = major * Math.cos(this.theta * turns) * (1 + minor * 0.1 * sinPhi);
            z = major * Math.sin(this.theta * turns) * (1 + minor * 0.1 * cosPhi);
            y = (this.theta * major * 0.15) + minor * Math.sin(this.phi * 2);
            break;
        case 'torus':
        default:
            x = (major + minor * cosPhi) * cosTheta;
            z = (major + minor * cosPhi) * sinTheta;
            y = minor * sinPhi * Math.sin(t * 0.5 + this.idx);
            break;
    }

    const alpha = Math.min(0.12, Math.max(0.03, 0.05 * (0.5 + (state.gravityPull || 1))));
    this._scratch = this._scratch || new THREE.Vector3();
    this._scratch.set(x, y, z);
    this.mesh.position.lerp(this._scratch, alpha);
}
```

## Next stages compiled
1. 1426 — optional Klein bottle / Hopf fibration geometry case.
2. 1427 — reaffirm SECURITY.md and env-check tree-gate.
3. 1428 — hold cascade healthy; further particle field bounds audit.

Numeral 137451921129154222. Paste not rewritten. No secrets. No device rooted.
Connecting: parallel pins in sibling repos.
