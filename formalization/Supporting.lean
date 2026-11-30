/- Closure semantics abstracted from the topology. The closure transport
   hypothesis is supplied by the analytic proof for its particular maps. -/
inductive Formula where
  | var : Nat → Formula
  | neg : Formula → Formula
  | and : Formula → Formula → Formula
  | close : Formula → Formula
  deriving Inhabited

def eval (cl : (X → Prop) → X → Prop) (v : Nat → X → Prop) :
    Formula → X → Prop
  | .var i => v i
  | .neg f => fun x => ¬ eval cl v f x
  | .and f g => fun x => eval cl v f x ∧ eval cl v g x
  | .close f => cl (eval cl v f)

theorem eval_pullback (p : X → Y)
    (cx : (X → Prop) → X → Prop) (cy : (Y → Prop) → Y → Prop)
    (transport : ∀ S x, cx (fun z => S (p z)) x = cy S (p x))
    (v : Nat → Y → Prop) (f : Formula) :
    eval cx (fun i x => v i (p x)) f = fun x => eval cy v f (p x) := by
  induction f with
  | var i => rfl
  | neg f ih => simp only [eval, ih]
  | and f g ihf ihg => simp only [eval, ihf, ihg]
  | close f ih =>
    funext x
    simp only [eval, ih]
    exact transport (eval cy v f) x

theorem validity_descends (p : X → Y)
    (onto : ∀ y, ∃ x, p x = y)
    (cx : (X → Prop) → X → Prop) (cy : (Y → Prop) → Y → Prop)
    (transport : ∀ S x, cx (fun z => S (p z)) x = cy S (p x))
    (vx : (Nat → X → Prop) → Prop) (vy : (Nat → Y → Prop) → Prop)
    (allowed : ∀ v, vy v → vx (fun i x => v i (p x)))
    (f : Formula) (valid : ∀ v, vx v → ∀ x, eval cx v f x) :
    ∀ v, vy v → ∀ y, eval cy v f y := by
  intro v hv y
  obtain ⟨x, rfl⟩ := onto y
  have h := valid _ (allowed v hv) x
  rw [eval_pullback p cx cy transport v f] at h
  exact h

#print axioms eval_pullback
#print axioms validity_descends
