(lang dune 2.3)

(generate_opam_files true)

(authors "Gabriel Nordeborn")

(maintainers "Gabriel Nordeborn")

(homepage "https://github.com/rescript-lang/rescript-vscode")

(bug_reports "https://github.com/rescript-lang/rescript-vscode/issues")

(package
 (name resgraph)
 (synopsis "ResGraph")
 (depends
  (ocaml
   (= 5.3.0))
  (ocamlformat
   (= 0.28.1))
  (cppo
   (= 1.8.0))
  (dune (= 3.18.2))
  (ppxlib (= 0.34.0))
  (wtf8 (= 1.0.2))
  (ppx_gen_rec (= 2.0.0))
  (ppx_deriving (= 6.0.3))))
