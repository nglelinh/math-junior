---
layout: thtt_article
title: "Phân chia lục giác đều, ghép thành hình vuông & Giải đáp «Tạo tứ diện từ tờ giấy hình chữ nhật»"
slug: "14-toan-hoc-muon-mau-phan-chia-luc-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi, An Minh"
issue: 386
month: "08"
year: 2009
magazine_pages: "29"
pages: "29"
lang: vi
permalink: /thtt/386/14-toan-hoc-muon-mau-phan-chia-luc-giac-deu/
---

## Phân chia lục giác đều, ghép thành hình vuông

*Phi Phi*

Ta có thể dễ dàng phân chia một lục giác đều thành các phần rời nhau rồi ghép tất cả các phần đó lại (không chờm lên nhau) để tạo thành một hình bình hành hoặc một hình chữ nhật. Việc ghép thành một hình vuông thú vị hơn nhiều.

**Dành cho bạn đọc:**

1. Hãy trình bày cách phân chia một lục giác đều thành $k = 6$ phần rời nhau rồi ghép tất cả các phần đó lại thành một hình vuông.
2. Bạn có thể làm như thế với $k = 5$ không?

---

## Giải đáp: Tạo tứ diện từ tờ giấy hình chữ nhật

*(Đề đăng trên THTT số 382, tháng 4 năm 2009)* — *An Minh*

### 1. Cách gấp và dán để tạo thành tứ diện gần đều

- **Cách 1 (Hình 1):** Trên hai cạnh đối $AD$ và $BC$ của tờ giấy hình chữ nhật $ABCD$, lấy các điểm $P, E, M, F, N$ sao cho

$$BM = MF = FN = NC = AP = PE.$$

Gấp tờ giấy theo các đường $AM, ME, EN, ND$. Dán mép $AB$ trùng với $DC$, $AE$ với $DE$, $BM$ với $FM$, $CN$ với $FN$, ta thu được tứ diện $AEMN$ (Hình 3). Khi đó $AM = ME = EN = ND$ và $AE = MN$, suy ra $AEMN$ là một tứ diện gần đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/14-hinh-1.svg' | relative_url }}" alt="Cách 1 gấp tờ giấy hình chữ nhật tạo tứ diện gần đều">
  <figcaption>Hình 1 — Cách 1 kẻ đường gấp trên tờ giấy hình chữ nhật $ABCD$.</figcaption>
</figure>

- **Cách 2 (Hình 2):** Lấy các điểm $G, K, F, E$ là trung điểm các cạnh tương ứng sao cho $AG = GB = CK = KD$ và $BF = FC = AE = ED$. Gấp tờ giấy theo các đường $EF, GF, GE, KF, KE$. Dán mép $AE$ với $DE$, $BF$ với $CF$, $AG$ với $BG$, $CK$ với $DK$, ta nhận được một tứ diện có bốn mặt bằng nhau và bằng các tam giác cân $GEF, KEF$ nên là tứ diện gần đều (trong trường hợp này các cạnh đều khác $16\text{ cm}$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/14-hinh-2.svg' | relative_url }}" alt="Cách 2 gấp tờ giấy hình chữ nhật tạo tứ diện gần đều">
  <figcaption>Hình 2 — Cách 2 kẻ đường gấp trên tờ giấy hình chữ nhật $ABCD$.</figcaption>
</figure>

### 2. Tính thể tích tứ diện $AEMN$

Xét tứ diện $AEMN$ tạo theo Cách 1 (Hình 3). Ta có $AE = MN = 16\text{ (cm)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/386/figures/14-hinh-3.svg' | relative_url }}" alt="Tứ diện gần đều AEMN và đường cao PF, MH">
  <figcaption>Hình 3 — Tứ diện gần đều $AEMN$.</figcaption>
</figure>

Do $\triangle AME = \triangle DNE$ nên $PM = PN = 13\text{ (cm)}$, suy ra $PF \perp MN$ (với $F$ là trung điểm $MN$). Kẻ $MH \perp PN$ tại $H$.

Vì $AE \perp PM$ và $AE \perp PN$ nên $AE \perp (PMN)$, suy ra $MH \perp AE$, do đó $MH \perp (AEN)$.

Trong tam giác vuông $PFM$, ta có:

$$PF = \sqrt{PM^2 - MF^2} = \sqrt{13^2 - 8^2} = \sqrt{105}\text{ (cm)}.$$

Từ $MH \cdot PN = MN \cdot PF$, suy ra $MH = \dfrac{MN \cdot PF}{PN}$.

Vậy thể tích tứ diện $AEMN$ là:

$$V_{AEMN} = \frac{1}{3} MH \cdot S_{AEN} = \frac{1}{3} \cdot \frac{MN \cdot PF}{PN} \cdot \frac{PN \cdot AE}{2} = \frac{1}{6} MN \cdot AE \cdot PF = \frac{16 \cdot 16 \cdot \sqrt{105}}{6} = \frac{128\sqrt{105}}{3} \approx 437{,}2\text{ (cm}^3\text{)}.$$

*Các bạn đọc gửi lời giải đúng và nhận tặng phẩm:* Đinh Thị Thùy Dung, Lê Thị Lý (A) (Thanh Hóa), Hà Đức Giang (Nam Định), Phạm Phú Hoàn (Hà Nam).
