---
layout: thtt_article
title: "Toán học muôn màu: Chia hình thành 3 phần bằng nhau — Giải đáp «Nối chuỗi dây chuyền»"
slug: "14-toan-hoc-muon-mau-chia-hinh-thanh-3-phan-bang-nhau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 320
month: "02"
year: 2004
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/320/14-toan-hoc-muon-mau-chia-hinh-thanh-3-phan-bang-nhau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Tiêu mục Toán học muôn màu">
</figure>

## Chia hình thành 3 phần bằng nhau

Ai cũng biết rằng trong tam giác $ABD$ đường trung tuyến $AM$ chia tam giác đó thành $2$ hình có diện tích bằng nhau. Từ một điểm $E$ trên cạnh $AB$ ($EA < EB$) của $\triangle ABC$ có thể chỉ kẻ $1$ đường thẳng $EM$ chia $\triangle ABC$ thành hai hình có diện tích bằng nhau như ở hình 1: Kẻ $AD \parallel EC$, lấy trung điểm $M$ của $BD$, nối $EM$. Ta có:
$$S_{EBM} = S_{EMD} = S_{EMC} + S_{ECD} = S_{EMC} + S_{EAC} = S_{EMCA}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/bia3-h1-chia-tam-giac.svg' | relative_url }}" alt="Hình 1 — Chia tam giác ABC thành hai phần có diện tích bằng nhau qua điểm E">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

1) Từ điểm $E$ trên cạnh $AB$ của $\triangle ABC$ hãy kẻ hai đường thẳng chia $\triangle ABC$ thành ba hình có diện tích bằng nhau.
2) Làm như câu trên khi thay $\triangle ABC$ bởi tứ giác $ABCD$.

---

## Giải đáp: Nối chuỗi dây chuyền

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/320/figures/bia3-h2-noi-chuoi-day-chuyen.svg' | relative_url }}" alt="Hình 2 — 13 chuỗi dây chuyền trong bài toán Nối chuỗi dây chuyền">
  <figcaption>Hình 2 — 13 chuỗi dây chuyền: $A_{10}, B_6, C_8, D_8, E_9, F_3, G_4, H_5, K_3, L_8, M_6, N_3, P_7$</figcaption>
</figure>

Kí hiệu các chuỗi với số vòng của nó như sau:
$$A_{10},\; B_6,\; C_8,\; D_8,\; E_9,\; F_3,\; G_4,\; H_5,\; K_3,\; L_8,\; M_6,\; N_3,\; P_7 \quad \text{(h. 2)}.$$

Để tạo thành dây chuyền kín thì số vòng phải làm hở phải bằng số chuỗi còn lại (sau khi làm hở các vòng), gọi số đó là $n$ ($n \le 13$). Số chuỗi bị làm hở tất cả các vòng (*chuỗi hở*) là $13 - n$. Mỗi chuỗi có ít nhất $3$ vòng nên xét số vòng làm hở thì $3(13 - n) \le n \Rightarrow 4n \ge 39 \Rightarrow n \ge 10$.

Số chuỗi còn lại càng ít thì số chuỗi hở càng nhiều $\Rightarrow$ số vòng của từng chuỗi hở càng ít. Khi hàn chú ý nối xen kẽ vòng to với vòng nhỏ.

1) Có nhiều cách nối dây chuyền trong $33$ phút $= (1 + 2)\text{ phút} \times 11\text{ (vòng)}$. Lúc đó $n = 11$, số chuỗi hở là $2$. Chẳng hạn là các cặp chuỗi $(H_5, B_6)$, $(H_5, M_6)$, $(G_4, P_7)$, $(F_3, C_8)$, $(F_3, D_8)$, $(F_3, L_8)$, $(K_3, C_8)$, $(K_3, D_8)$, $(K_3, L_8)$, $(N_3, C_8)$, $(N_3, D_8)$, $(N_3, L_8)$. Có thể lấy cặp chuỗi $(F_3, P_7), \dots$ và làm hở $1$ vòng ở một chuỗi khác.

2) Thời gian ít nhất để nối dây chuyền là $30\text{ phút} = (1 + 2)\text{ phút} \times 10\text{ (vòng)}$.

Số chuỗi hở là $3$, đó là các chuỗi $(F_3, K_3, G_4)$, $(F_3, N_3, G_4)$, $(N_3, K_3, G_4)$. Có thể lấy $3$ chuỗi hở $F_3, K_3, N_3$ và $1$ vòng hở ở một chuỗi khác.

*Các bạn trình bày lời giải tốt, sớm, được nhận tặng phẩm:* Chu Tiến Anh (Bắc Ninh), Trần Minh Tuấn (Hà Tây), Nguyễn Sao Mai (Thanh Hóa), Nguyễn Khánh Tùng (Hà Tĩnh), Nguyễn Thị Thanh Thủy (Hải Phòng), Lê Thị Huệ (Thừa Thiên – Huế).
