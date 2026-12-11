---
layout: thtt_article
title: "Đặt bi trên bảng & Giải đáp: Sắp xếp quầy hàng"
slug: "13-toan-hoc-muon-mau-dat-bi-tren-bang"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 337
month: "07"
year: 2005
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/337/13-toan-hoc-muon-mau-dat-bi-tren-bang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Đặt bi trên bảng

Cho bảng chữ thập gồm $20$ ô vuông (hình 1). Hỏi có thể đặt ít nhất bao nhiêu viên bi trên các ô vuông, mỗi ô không quá $1$ viên bi, sao cho trong bất cứ $4$ ô vuông nào mà tâm của chúng tạo thành $4$ đỉnh của một hình vuông thì ít nhất có $1$ ô vuông chứa bi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/muon-mau-hinh-1-chu-thap.svg' | relative_url }}" alt="Hình 1 — Bảng chữ thập gồm 20 ô vuông">
  <figcaption>Hình 1</figcaption>
</figure>

## Giải đáp: Sắp xếp quầy hàng

*(Đề đăng trên THTT số 331 tháng 1.2005)*

Kí hiệu $10$ mặt hàng như ở hình 2.

*Nhận xét:* Mặt hàng $e$ tiếp giáp với $6$ mặt hàng $b, c, d, h, i, f$ nên không thể chuyển đổi cho nhau được. Như vậy chỉ có $3$ cách *chuyển ra* là $e \to a$, $e \to g$, $e \to k$ và có $3$ cách *chuyển vào* là $a \to e$, $g \to e$, $k \to e$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/muon-mau-hinh-2-3-quay-hang.svg' | relative_url }}" alt="Hình 2 và Hình 3 — Sơ đồ kí hiệu 10 mặt hàng">
  <figcaption>Hình 2 và Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/figures/muon-mau-6-kieu.svg' | relative_url }}" alt="6 kiểu sắp xếp A, B, C, D, E, F">
  <figcaption>Các kiểu sắp xếp A, B, C, D, E, F</figcaption>
</figure>

Cách chuyển $e \to g$, $e \to k$ chỉ là cách chuyển $e \to a$ rồi quay một góc $120^\circ$ quanh tâm hình vuông $e$ hoặc lấy đối xứng qua trục thẳng đứng, nên chỉ cần xét một cách chuyển ra $e \to a$. Khi đó kết hợp với cách chuyển vào thì có $2$ trường hợp: $a \to e$ hoặc $g \to e$ (trường hợp $k \to e$ chỉ là việc lấy đối xứng qua trục thẳng đứng của cách chuyển $g \to e$), vì vậy ta chỉ xét $2$ trường hợp:

1. $e \to a$ và $a \to e$. Các vị trí $b, c$ (h. 2) chỉ có thể đổi chỗ cho $g, k$, giả sử $g$ ở bên trái $k$ (h. 3). Vị trí $d$ (h. 2) chỉ có thể là $i$ (nếu là $f$ dẫn đến mâu thuẫn). Từ đó hình 2 chuyển được thành hình 3 và nếu lấy đối xứng qua trục thẳng đứng hoặc quay một góc $120^\circ$ quanh tâm của hình vuông ở chính giữa ta được thêm các hình khác.
2. $e \to a$ và $g \to e$. Lập luận tương tự như trên từ hình 2 chuyển được thành hình mới có các vị trí $e, h, d$ nằm ở $3$ đỉnh hình tam giác nhưng không thỏa mãn giả thiết là chỉ có mặt hàng số $1$ hoặc số $2$ luôn đặt trên cùng.

Vậy chỉ có $12$ kiểu sắp xếp khác nhau là: $A, B, C, D, E, F$ và $6$ kiểu đối xứng qua trục thẳng đứng tương ứng của các kiểu trên là $A', B', C', D', E', F'$ có mặt hàng số $1$ hoặc số $2$ ở trên cùng.

Tuy nhiên khi chuyển liên tiếp mà không lặp lại kiểu nào trước đó thì chỉ có thể đi qua $8$ kiểu. Chẳng hạn:

$$A \to B \to A' \to B' \to C \to F' \to C' \to F$$

hoặc

$$A \to B' \to E \to B \to C' \to D' \to C \to D.$$

Bạn *Nguyễn Mạnh Nhất*, 11A1, THPT Thuận Thành I, **Bắc Ninh** có lời giải tốt được nhận tặng phẩm.
