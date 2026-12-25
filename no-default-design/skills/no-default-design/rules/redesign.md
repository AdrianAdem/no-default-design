# Redesigns of existing sites: rebuild, do not edit

When a project starts from an existing site, whether a previous version, a
client's old site, or a design-tool export, the existing code is a strong
anchor. Editing it conservatively preserves its layout, components, and rhythm,
which is exactly the look a redesign exists to replace. Color and font swaps on
old structure are not a redesign.

Rule: treat the existing code **only as a content source**. Extract the texts,
the page and section inventory, URLs and paths, meta tags and SEO content,
structured data, and FAQ content.

Then do not edit the old files. Build the new presentation layer from scratch in
a separate directory such as `/v2`, derived exclusively from the chosen
direction and its token system. No layout pattern, component, or section
structure may be carried over. If a rebuilt section looks like its old
counterpart, that is a failure, not continuity. The rebuild replaces the old
version at the end.

What survives a redesign: content, editable but the same substance; URLs and
paths; meta descriptions; structured data; FAQ content.

What never survives: the old presentation layer.
