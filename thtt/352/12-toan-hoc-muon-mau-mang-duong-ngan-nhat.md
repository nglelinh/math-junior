---
layout: thtt_article
title: "Giải đáp bài «Mạng đường ngắn nhất»"
slug: "12-toan-hoc-muon-mau-mang-duong-ngan-nhat"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 352
month: "10"
year: 2006
magazine_pages: "29, tiếp 15"
pages: "29, tiếp 15"
lang: vi
permalink: /thtt/352/12-toan-hoc-muon-mau-mang-duong-ngan-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/photos/banner-toan-hoc-muon-mau.webp' | relative_url }}" alt="Toán học muôn màu">
</figure>

*(Đề đăng trên THTT số 348 tháng 6/2006)*

**1)** Trong tứ giác lồi $ABCD$ giả sử $AC$ cắt $BD$ tại $M$ và $N$ là một điểm bất kì (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/thmm-hinh-1.svg' | relative_url }}" alt="Hình 1 — Mạng đường ngắn nhất trong tứ giác lồi">
  <figcaption>Hình 1</figcaption>
</figure>

Dễ thấy
$$(NA + NC) + (NB + ND) \ge AC + BD = MA + MB + MC + MD.$$
Đẳng thức xảy ra chỉ khi $N$ trùng với $M$. Vậy $M$ là điểm cần tìm.

**2)** Cho hình chữ nhật $ABCD$ với $AB = a$, $AD = b$ với $a \le b$. Gọi $E, F$ theo thứ tự là trung điểm của $AB, CD$ (hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/352/figures/thmm-hinh-2.svg' | relative_url }}" alt="Hình 2 — Mạng đường ngắn nhất trong hình chữ nhật">
  <figcaption>Hình 2</figcaption>
</figure>

Lấy các điểm $M, N$ thuộc đoạn thẳng $EF$ sao cho $\widehat{AMB} = \widehat{CND} = 120^\circ$ thì $MB = \dfrac{a\sqrt{3}}{3}$ và $EM = \dfrac{MB}{2} = \dfrac{a\sqrt{3}}{6}$.

Đặt
$$x = MA + MB + MN + NC + ND = MN + 4MB = EF + 4MB - 2EM = b + a\sqrt{3}.$$
Ta sẽ chứng tỏ rằng $M, N$ là các điểm cần tìm.

Giả sử $P, Q$ là hai điểm tùy ý, đặt
$$y = PA + PB + PQ + QC + QD.$$
Lấy $H, K$ trên $EF$ sao cho $PH \perp EF$ và $QK \perp EF$ (có thể $P$ trùng $H$; $Q$ trùng $K$; $H$ trùng $K$). Đặt $t = HA + HB + HK + KC + KD$.

Trên hình 2 dễ thấy $PQ \ge HK$;
$$PA + PB = PL + PB \ge BL = HA + HB.$$
Tương tự có $QC + QD \ge KC + KD$.

Từ ba bất đẳng thức này có $y \ge t$ nên ta chỉ cần chứng tỏ $t \ge x$.

Khi chứng minh ta chỉ cần xét tia $HK$ cùng chiều với tia $EF$ vì nếu ngược chiều thì $t$ càng lớn hơn.

- Nếu $HK$ và $MN$ có điểm chung $G$ thì $M$ và $N$ tương ứng là điểm Torricelli của tam giác $GAB$ và $GCD$ nên ta có
$$t = (HA + HB + HG) + (GK + KC + KD) \ge (MA + MB + MG) + (GN + NC + ND) = x.$$
- Nếu $HK$ và $MN$ không có điểm chung, chẳng hạn đoạn $HK$ thuộc tia $ME$, bạn đọc tự vẽ hình (nếu $HK$ thuộc tia $NF$ thì lập luận tương tự). Xét tam giác $KCD$ có điểm Torricelli là $N$ nên
$$KC + KD > KN + NC + ND;$$
tam giác $NAB$ có điểm Torricelli là $M$ nên
$$HA + HB + HK + KN > MA + MB + MN.$$
Cộng theo từng vế hai bất đẳng thức này được $t > x$.

Vậy tổng $x = MA + MB + MN + NC + ND = b + a\sqrt{3}$ là mạng đường ngắn nhất.

### Các bạn có lời giải đúng

1. Trần Thế Phúc, 10A1, THPT chuyên Nguyễn Trãi, TP Hải Dương.
2. Tạ Đức Thành, 8A3, THCS Lâm Thao, Phú Thọ.
3. Nguyễn Phi Hùng, 10CT, khối PTCT, trường ĐHKHTN Huế, Thừa Thiên – Huế.
4. Hồ Văn Pháp, 11A1, THPT An Nhơn 1, Bình Định.

*Phi Phi*
