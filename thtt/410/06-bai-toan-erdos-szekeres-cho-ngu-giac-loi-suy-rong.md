---
layout: thtt_article
title: "Bài toán Erdős–Szekeres cho ngũ giác lồi suy rộng"
slug: "06-bai-toan-erdos-szekeres-cho-ngu-giac-loi-suy-rong"
section: "Bạn đọc tìm tòi"
author: "Đoàn Hữu Dũng (Liên đoàn Cờ Việt Nam), Nguyễn Tiến Thịnh (HV Cao học, ĐHSP Thái Nguyên)"
issue: 410
month: "08"
year: 2011
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/410/06-bai-toan-erdos-szekeres-cho-ngu-giac-loi-suy-rong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

### 1. Giới thiệu bài toán

Năm 1932, Esther Klein nhận xét: *Mọi tập năm điểm trên mặt phẳng ở vị trí tổng quát (không có ba điểm nào thẳng hàng) đều chứa bốn điểm là đỉnh của tứ giác lồi.* Năm 1935, Erdős–Szekeres nêu giả thuyết:

**Giả thuyết Erdős–Szekeres.** *Mọi tập hợp trên mặt phẳng gồm không ít hơn $2^{n-2} + 1$ điểm ($n \in \mathbb{N}, n \ge 3$) ở vị trí tổng quát đều chứa $n$ điểm là đỉnh của đa giác lồi.*

Sau ba phần tư thế kỉ, giả thuyết mới được chứng minh cho $n = 3, 4, 5$, còn trường hợp $n = 6$ được George Szekeres và Lindsay Peters chứng minh nhờ máy tính năm 2006.

### 2. Đa giác lồi suy rộng

Khi bỏ điều kiện "vị trí tổng quát" (cho phép có các điểm thẳng hàng), ta mở rộng khái niệm đa giác lồi:

**Định nghĩa đa giác lồi suy rộng.** Cho tập $\Omega$ gồm hữu hạn điểm trên mặt phẳng, kí hiệu bao lồi của $\Omega$ là $\mathrm{conv}\Omega$ và biên của nó là $\partial\mathrm{conv}\Omega$. Ta nói $\Omega$ là **đa giác lồi suy rộng** nếu mọi điểm của $\Omega$ đều nằm trên biên $\partial\mathrm{conv}\Omega$. (Thí dụ: ba điểm thẳng hàng là tam giác suy rộng, bốn điểm thẳng hàng là tứ giác lồi suy rộng,...)

**Định nghĩa cấu hình $(s, i, j)$ của tập $\Omega$.** Kí hiệu $\Omega_1 = \Omega \setminus \partial\mathrm{conv}\Omega$ và $\Omega_2 = \Omega \setminus (\partial\mathrm{conv}\Omega \cup \partial\mathrm{conv}\Omega_1)$. Ta nói $\Omega$ có cấu hình $(s, i, j)$ nếu $|\partial\mathrm{conv}\Omega| = s$, $|\partial\mathrm{conv}\Omega_1| = i$ và $|\partial\mathrm{conv}\Omega_2| = j$.

### 3. Tồn tại ngũ giác lồi suy rộng

**Bài toán.** *Cần tối thiểu bao nhiêu điểm ở vị trí bất kì để có thể lấy ra được năm điểm là đỉnh của một ngũ giác lồi suy rộng?*

**Mệnh đề.** *Mọi tập có ít nhất chín điểm trên mặt phẳng ở vị trí bất kì đều chứa năm điểm là đỉnh của đa giác lồi suy rộng.*

**Chứng minh.** Trước hết, Hình 1 minh họa $8$ điểm không chứa $5$ điểm nào lập thành ngũ giác lồi suy rộng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-1.svg' | relative_url }}" alt="Hình 1 — Cấu hình 8 điểm không chứa ngũ giác lồi suy rộng">
  <figcaption>Hình 1</figcaption>
</figure>

Giả sử $|\Omega| = 9$. Nếu $|\partial\mathrm{conv}\Omega| \ge 5$ thì chọn $5$ điểm bất kì trên biên này. Do đó chỉ cần xét $|\partial\mathrm{conv}\Omega| \in \{3, 4\}$. Tương tự, đặt $\Omega_1 = \Omega \setminus \partial\mathrm{conv}\Omega$, chỉ cần xét $|\partial\mathrm{conv}\Omega_1| \in \{3, 4\}$. Như vậy còn bốn cấu hình: $(4, 4, 1)$, $(4, 3, 2)$, $(3, 4, 2)$ và $(3, 3, 3)$. Vì $(3, 3, 3)$ chứa $(3, 3, 2)$ và $(4, 3, 2)$ chứa $(4, 3, 1)$, chỉ cần chứng minh cho $(3, 3, 2)$, $(4, 3, 1)$, $(3, 4, 2)$ và $(4, 4, 1)$.

**Cấu hình $(3, 3, 2)$.** Gọi $E, F$ là hai điểm trong tam giác $ABC$. Các tia $FA, FB, EA, EC$ chia mặt phẳng thành ba miền lồi: miền (I) giới hạn bởi tia $EC$, tia đối tia $AF$ và đoạn $AE$; miền (II) giới hạn bởi tia đối các tia $AF, BF$ và đoạn $AB$; miền (III) giới hạn bởi tia $FB$, đoạn $FE$ và tia $EC$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-2.svg' | relative_url }}" alt="Hình 2 — Cấu hình (3, 3, 2)">
  <figcaption>Hình 2</figcaption>
</figure>

Nếu một đỉnh của $\partial\mathrm{conv}\Omega$ thuộc miền (III) thì nó cùng $B, F, E, C$ tạo thành ngũ giác lồi (suy rộng). Ngược lại, phải có ít nhất một trong hai miền (I) hoặc (II) chứa hai đỉnh của $\partial\mathrm{conv}\Omega$; hai đỉnh đó cùng $A, E, C$ (hoặc $A, F, B$) tạo thành ngũ giác lồi suy rộng.

**Cấu hình $(4, 3, 1)$.** Tam giác $ABC$ chứa điểm $P$ bên trong. Ba tia $PA, PB, PC$ chia mặt phẳng thành ba miền lồi (I), (II), (III). Vì $|\partial\mathrm{conv}\Omega| = 4$ nên có một miền (chẳng hạn miền (II)) chứa hai đỉnh $R, Q$ của $\partial\mathrm{conv}\Omega$. Khi ấy $A, B, P, R, Q$ là năm đỉnh của ngũ giác lồi suy rộng (Hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-3.svg' | relative_url }}" alt="Hình 3 — Cấu hình (4, 3, 1)">
  <figcaption>Hình 3</figcaption>
</figure>

**Cấu hình $(3, 4, 2)$.** Tứ giác $ABCD$ chứa $E, F$ bên trong. Các tia $FA, FB, EC, ED$ chia mặt phẳng thành bốn miền lồi (I), (II), (III), (IV) (Hình 4). Nếu có một đỉnh $N \in \partial\mathrm{conv}\Omega$ thuộc miền (II) thì $N, A, F, E, D$ (hoặc $N, B, F, E, C$ nếu $N$ thuộc miền (IV)) lập thành ngũ giác lồi suy rộng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-4.svg' | relative_url }}" alt="Hình 4 — Cấu hình (3, 4, 2) trường hợp N thuộc miền (II)">
  <figcaption>Hình 4</figcaption>
</figure>

Ngược lại, ít nhất một trong hai miền (I) hoặc (III) chứa hai đỉnh $M, N$ của $\partial\mathrm{conv}\Omega$; khi đó $A, F, B, M, N$ là năm đỉnh của một ngũ giác lồi suy rộng (Hình 5).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-5.svg' | relative_url }}" alt="Hình 5 — Cấu hình (3, 4, 2) trường hợp M, N thuộc miền (III)">
  <figcaption>Hình 5</figcaption>
</figure>

**Cấu hình $(4, 4, 1)$.** Gọi $A, B, C, D$ là các đỉnh của $\partial\mathrm{conv}\Omega_1$ và $M$ nằm trong tứ giác $ABCD$. Chia tứ giác bởi đường chéo $AC$:
- *Khả năng 1:* $M$ nằm trong $\triangle ABC$ hoặc $\triangle ACD$, quy về cấu hình $(4, 3, 1)$.
- *Khả năng 2:* $M$ thuộc đường chéo $AC$ (nên $A, M, C$ thẳng hàng). Đường thẳng $AC$ chia mặt phẳng thành hai miền; vì $|\partial\mathrm{conv}\Omega| = 4$ nên có ít nhất hai đỉnh của $\partial\mathrm{conv}\Omega$ nằm cùng một miền, và hai đỉnh đó cùng $A, M, C$ tạo thành ngũ giác lồi suy rộng (Hình 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/410/figures/06-hinh-6.svg' | relative_url }}" alt="Hình 6 — Cấu hình (4, 4, 1)">
  <figcaption>Hình 6</figcaption>
</figure>

Mệnh đề được chứng minh xong. $\square$

**Hệ quả.** *Giả thuyết Erdős–Szekeres đúng cho trường hợp $n = 3, 4, 5$.*
