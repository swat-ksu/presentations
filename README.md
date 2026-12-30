# SwAT's Presentations

SwAT exists to educate its members. We kickstart and supplement that process with in-person presentations.

Members may work on presentations for SwAT in this repo, using either `typst` or `Microsoft PowerPoint`.

Using typst, which is a "markup-based typsetting system", slides may be created using typst code and then stored and viewed on GitHub easily. Typst source files are plain text and thus easy to diff and smaller to store using git.

Powerpoint is more accessible for most students and thus we support the creation of presentations using it, but it's much harder to diff and uses more storage. If you make many commits on a branch that update your pptx, use a **squash merge** to merge it into main so that storage is conserved. Please also avoid using many high-res images.  

## Getting started with Typst 

`@avalsch` has created a superb typst `swat-doc.typ` format and example/tutorial. 

Please refer to that and the typst documentation before setting out!

---

The easiest way to compile and natively preview your typst documents is to download the `Tinymist Typst` extenstion on vscode

To manually compile a pdf of your presentation, run:

```sh
typst compile <your-pres>/main.typ --root ../
```
