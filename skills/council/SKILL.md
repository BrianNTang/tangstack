---
name: council
description: >
  Compatibility entry for saved Council invocations and explicit selection of
  council or council N. Forward the original request and approval conditions to
  Summit. Use summit for new requests. Discussion of the migration alone
  does not start a review.
---

# Council compatibility

Load [Summit](../summit/SKILL.md) or resolve the installed `summit` skill by name. Follow its instructions once, using its own directory for references. Treat this invocation as **legacy Council** even if the host passes only the arguments. Preserve the full request, including scope, thresholds, conditions and prior sign-off requirements. For example, a leading `9` after selecting `council` means “Council 9”.

If Summit is unavailable, withhold approval and take no dependent action. Explain that Council now requires Summit. Ask the user to install `summit` from Tangstack alongside `council` or enable the full plugin, then retry the original request.
