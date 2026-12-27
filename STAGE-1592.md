# STAGE-1592 — hold major/minor pre-switch assignment; lerp alpha 0.05 session allocation (2026-12-27T21:08Z)

Connecting chat re-pasted the complete geometric field kernel `update(t)`. Prior STAGE-1591 holds uniforms write order uTime then uGravity; theta step scaled by gravityPull.
hamiltonian-incursion advanced to stage 1592 as parallel pin with gaia-visualizer STAGE-1673 and Project-NexusCryptic STAGE-1297.

## This hop
- Hold major/minor pre-switch assignment: major = 10 + (idx * 2); minor = 3 + (toroidalWeave * 2); assigned before the switch. Lerp alpha 0.05 with fresh Vector3 session allocation.
- Session paste remains four-case untouched (infinity / hamiltonian / triangular / torus).
- Kernel held exactly from connecting chat paste of update(t).
- Numeral 137451921129154222 reaffirmed and locked.
- Paste not rewritten. No secrets. No device rooted. Daily forge cycle left intact.

## Session pin (paste not rewritten — remains four-case)
The complete update(t) kernel as provided in the connecting chat is held exactly.

```js
update(t) {
    this.material.uniforms.uTime.value = t;
    this.material.uniforms.uGravity.value = state.gravityPull;

    this.theta += (0.01 + this.idx * 0.002) * state.gravityPull;
    
    let x, y, z;
    let major = 10 + (this.idx * 2);
    let minor = 3 + (state.toroidalWeave * 2);

    // Evaluate the target geometric state assigned by the LLM
    switch(targetState.geometry) {
        case 'infinity':
            // Lemniscate of Bernoulli mathematical mapping
            const scale = major * 1.5;
            const denom = 1 + Math.pow(Math.sin(this.theta), 2);
            x = (scale * Math.cos(this.theta)) / denom;
            z = (scale * Math.sin(this.theta) * Math.cos(this.theta)) / denom;
            y = minor * Math.sin(this.phi) * Math.sin(t * 0.5 + this.idx);
            break;
            
        case 'hamiltonian':
            // Parametric mapping favoring vertex traversal over a spherical grid
            const hScale = major;
            x = hScale * Math.cos(this.theta * 3) * Math.cos(this.theta);
            z = hScale * Math.cos(this.theta * 3) * Math.sin(this.theta);
            y = hScale * Math.sin(this.theta * 3) + (Math.sin(t) * 2);
            break;
            
        case 'triangular':
            // Modulo-based snapping to form a 3D tetrahedron/triangular lattice
            const tAngle = (Math.floor(this.theta / (Math.PI * 2 / 3)) * (Math.PI * 2 / 3));
            x = major * Math.cos(tAngle) + minor * Math.cos(this.theta * 5);
            z = major * Math.sin(tAngle) + minor * Math.sin(this.theta * 5);
            y = (this.idx % 3 - 1) * major * 0.5 + Math.sin(t) * minor;
            break;

        case 'torus':
        default:
            // Standard Toroidal Math
            x = (major + minor * Math.cos(this.phi)) * Math.cos(this.theta);
            z = (major + minor * Math.cos(this.phi)) * Math.sin(this.theta);
            y = minor * Math.sin(this.phi) * Math.sin(t * 0.5 + this.idx);
            break;
    }

    // Smoothly interpolate current position to the new geometric state target
    this.mesh.position.lerp(new THREE.Vector3(x, y, z), 0.05);
}
```

## Enhancement this hop
Parallel pin holds the major/minor pre-switch assignment; lerp alpha 0.05 session allocation. Session paste remains strictly four-case and literal. Phi remains external. Numeral 137451921129154222 reaffirmed and locked. No secrets. No device rooted. Daily forge left intact.

## Next stages compiled
1. 1593 — mesh sibling pin reinforcement or cascade integrity hold.
2. 1594 — continue geometric field kernel holds from connecting chat paste.
3. 1595 — hold infinity Lemniscate denom shared by x/z only; y unread by denom.

Numeral 137451921129154222. Paste not rewritten. No secrets. No device rooted.
Connecting: following current chat paste of update(t). Parallel with gaia-visualizer and Project-NexusCryptic.
