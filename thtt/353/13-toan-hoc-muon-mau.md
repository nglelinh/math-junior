---
layout: thtt_article
title: "Phân chia hình vuông thành các tam giác có diện tích bằng nhau & Giải đáp bài «Khăn chữ nhật phủ mặt bàn tròn»"
slug: "13-toan-hoc-muon-mau"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 353
month: "11"
year: 2006
magazine_pages: "30, tiếp tr. 31"
pages: "30–31"
lang: vi
permalink: /thtt/353/13-toan-hoc-muon-mau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/photos/banner-thmm.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Phân chia hình vuông thành các tam giác có diện tích bằng nhau

Ta dễ dàng phân chia một hình vuông thành hai (hoặc bốn) tam giác vuông cân bằng nhau khi kẻ một (hoặc hai) đường chéo của hình vuông đó. Chú ý rằng các tam giác này rời nhau và nguyên vẹn (không được ghép từ các mảnh nhỏ).

**Dành cho bạn đọc:**
1. Hãy trình bày cách phân chia một hình vuông thành $2n$ ($n$ nguyên dương) tam giác bằng nhau.
2. Bạn có thể phân chia hình vuông thành ba tam giác có diện tích bằng nhau không? Giải thích câu trả lời.

## Giải đáp bài: Khăn chữ nhật phủ mặt bàn tròn

*(Đề đăng trên THTT số 349, tháng 7.2006)*

Nếu gập khăn theo đường thẳng $EF$ đi qua tâm $Q$ của hình chữ nhật $ABCD$ thì hình mới được gập sẽ đối xứng qua đường thẳng $QO$ vuông góc với $EF$ tại điểm $Q$. Đặt $AB = a\text{ (cm)}$, $AD = 2a\text{ (cm)}$.

### 1) Gập khăn thành hình ngũ giác $CB'EFD$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/thmm-hinh-1.svg' | relative_url }}" alt="Hình 1 — Gập khăn ABCD thành ngũ giác CB'EFD">
  <figcaption>Hình 1</figcaption>
</figure>

Người phục vụ gập khăn $ABCD$ thành hình ngũ giác $CB'EFD$ phủ hình tròn tâm $O$ bán kính $OQ = OM = r$ (h. 1).

Dễ thấy $\triangle COM \backsim \triangle CQN$ nên:

$$\frac{CO}{OM} = \frac{CQ}{QN} \implies (CQ - r)a = CQ \cdot r \implies r(CQ + a) = a \cdot CQ.$$

Trong $\triangle CQN$ vuông có $CQ^2 = QN^2 + CN^2 = a^2 + \dfrac{a^2}{4} = \dfrac{5a^2}{4} \implies CQ = \dfrac{a\sqrt{5}}{2}$.

Vậy:

$$r = \frac{a \cdot a\sqrt{5}}{a\sqrt{5} + 2a} = (5 - 2\sqrt{5})a \implies 2r = (10 - 4\sqrt{5})a \approx 1{,}055a.$$

Với $a = 100\text{ (cm)}$ thì $2r \approx 105{,}5\text{ (cm)}$. Người phục vụ gập khăn như thế thì phủ kín mặt bàn tròn.

### 2) Gập khăn thành hình $A'B'EFDCP$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/353/figures/thmm-hinh-2.svg' | relative_url }}" alt="Hình 2 — Gập khăn ABCD thành hình A'B'EFDCP">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử gập khăn $ABCD$ thành hình $A'B'EFDCP$ với $PQ = 2r$ (h. 2). Kẻ $OM \perp A'B'$ tại $M$. Đặt $HM = KN = x$.

Trong $\triangle QPK$ vuông có $PQ^2 = PK^2 + QK^2$ hay:

$$4r^2 = \frac{a^2}{4} + (a - x)^2. \qquad (*)$$

Mặt khác có $OM \ge r$. Vì $OM = OH + HM$ nên:

$$\frac{a - x}{2} + x \ge r \implies a + x \ge 2r. \qquad (**)$$

Từ $(*)$ và $(**)$ dẫn đến $x \ge \dfrac{a}{16}$. Theo $(*)$ để $r$ lớn nhất thì $x$ phải nhỏ nhất, lúc đó $x = \dfrac{a}{16}$. Thay vào $(*)$ được:

$$2r = \frac{17}{16}a = 1{,}0625a.$$

Lấy $a = 100\text{ (cm)}$ thì $2r = 106{,}25\text{ (cm)}$. $\blacksquare$

Bạn Nguyễn Duy Cương (9A, THCS Tô Hiệu, TX. Nghĩa Lộ, Yên Bái) giải tốt bài này.
