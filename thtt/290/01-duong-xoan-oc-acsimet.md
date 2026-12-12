---
layout: thtt_article
title: "Đường xoắn ốc Acsimet & Giải đáp: Hình chữ nhật vàng trong không gian"
slug: "01-duong-xoan-oc-acsimet"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 290
month: "08"
year: 2001
magazine_pages: "Bìa 2 & tr. 7"
pages: "Bìa 2 & tr. 7"
lang: vi
permalink: /thtt/290/01-duong-xoan-oc-acsimet/
---

## Đường xoắn ốc Acsimet

Trong số báo trước đã giới thiệu đường xoắn ốc vàng, mời các bạn tiếp tục làm quen với một số dạng đường xoắn ốc.

Cho đoạn thẳng $OA = r$, xuất phát từ tia $Ox$ cố định, quay nhiều vòng quanh điểm gốc $O$, đồng thời $r$ tăng dần (hay giảm dần) khi quay ngược chiều (hay cùng chiều) kim đồng hồ thì điểm $A$ vạch nên một đường xoắn ốc (Hình 1). Chính xác hơn đường xoắn ốc được biểu thị bởi phương trình $r = f(\varphi)$ với $\varphi$ là số đo góc $AOx$ bằng radian ($-\infty < \varphi < +\infty$) còn $f$ là hàm đơn điệu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/photos/acsimet-hinh1.webp' | relative_url }}" alt="Hình 1 — Đường xoắn ốc Acsimet trong tự nhiên và rãnh đĩa hát">
  <figcaption>Hình 1</figcaption>
</figure>

**Đường xoắn ốc Acsimet ($\mathcal{A}$)** biểu thị bởi phương trình $r = k\varphi$ ($k$ gọi là hệ số tỉ lệ) và có 2 nhánh đối xứng nhau qua $Oy$ ứng với $0 \le \varphi < \infty$ (hình 1 phía trên) và $-\infty < \varphi \le 0$. Đường rãnh của đĩa hát là hình ảnh của đường xoắn ốc Acsimet.

**Tính chất.** $\mathcal{A}$ chia tia $Ot$ bất kì thành các đoạn thẳng bằng nhau (không kể đoạn ứng với $-2\pi < \varphi < 2\pi$) với khoảng cách $a = EA = AF = 2\pi k$ (vì $AF = OF - OA = k(\varphi + 2\pi) - k\varphi = 2\pi k$).

**Cách dựng $\mathcal{A}$ với $0 \le \varphi < \infty$:**
- Trên $Ox$ lấy $OA = a = 2\pi k$.
- Dựng $n$ tia $Ot_i$ ($i = 1, 2, \ldots, n$; coi $Ot_n$ trùng $Ox$) tạo thành $n$ góc bằng nhau chung đỉnh $O$.
- Trên các tia $Ot_i$ lấy $OA_i = \dfrac{ia}{n}$ (coi $A_n \equiv A$) được các điểm $O, A_1, A_2, \ldots, A_n$ nằm trên $\mathcal{A}$ của vòng quay thứ nhất ($0 \le \varphi \le 2\pi$).
- Trên các tia $Ot_i$ lấy các điểm $B_i$ sao cho $OB_i = OA_i + a$ được các điểm $B_1, B_2, \ldots, B_n$ nằm trên $\mathcal{A}$ của vòng quay thứ hai. Tiếp tục như thế.

**Cách dựng tiếp tuyến $My$ tại điểm $M$ của $\mathcal{A}$ ứng với $OM = k\varphi$:**
- Dựng tam giác vuông $OMN$ sao cho $\widehat{NOx} = \varphi + \dfrac{\pi}{2}$ và $ON = k$.
- Kẻ $My \perp MN$ sao cho $\widehat{OMy} = \widehat{MNO} = \alpha < \dfrac{\pi}{2}$, ta có $\tan\alpha = \dfrac{OM}{k} = \varphi$.

Khi $\varphi$ khá lớn thì $\mathcal{A}$ gần thành đường tròn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/acsimet-tiep-tuyen.svg' | relative_url }}" alt="Cách dựng tiếp tuyến My của đường xoắn ốc Acsimet">
  <figcaption>Dựng tiếp tuyến $My$ tại điểm $M$ của đường xoắn ốc Acsimet</figcaption>
</figure>

**Dành cho bạn đọc:** Dựng hai đường xoắn ốc Acsimet $\mathcal{A}_1$ và $\mathcal{A}_2$ ($\varphi \ge 0$) ứng với các khoảng cách $OA = 1{,}2\text{ cm}$ và $OB = 2{,}4\text{ cm}$ (lấy $n = 12$). Tính góc (theo độ) $\alpha_1$ giữa tiếp tuyến $My_1$ với $\mathcal{A}_1$ ứng với $\varphi_1 = 4\pi$, tính góc $\alpha_2$ giữa tiếp tuyến $My_2$ với $\mathcal{A}_2$ ứng với $\varphi_2 = 2\pi$.

---

## Giải đáp: Hình chữ nhật vàng trong không gian

Gọi $A, B, C, D, E, F, K\ldots$ là các đỉnh của khối đa diện $(N)$ 20 mặt tâm $O$. Gọi $M, N\ldots$ là các đỉnh của khối đa diện $(T)$ 12 mặt tâm $O$. Gọi $G$ là tâm $\triangle ABC$ đều cạnh $c = AB = AC = BC = KF$. Đặt $OA = OD = R$, $OM = R_0$, $OG = r$, $AG = k$, $AM = k_0$, $MN = c_0$. Chú ý rằng $O, G, M$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/290/figures/hinh-chu-nhat-vang-hinh2.svg' | relative_url }}" alt="Hình 2 — Khối 20 mặt đều và khối 12 mặt đều nội tiếp">
  <figcaption>Hình 2</figcaption>
</figure>

a) Xét ngũ giác đều $BCDEF$ có $\dfrac{FK}{FD} = \dfrac{BC}{BD} = \dfrac{\sqrt{5} - 1}{2}$ $(1)$.

Trong $\triangle FDK$ vuông có $4R^2 = FK^2 + FD^2$ $(2)$.

Từ $(1), (2)$ có $c = \sqrt{\dfrac{10 - 2\sqrt{5}}{5}}\,R$; $k = AG = \dfrac{c}{\sqrt{3}} = \sqrt{\dfrac{10 - 2\sqrt{5}}{15}}\,R$. Từ $r^2 = R^2 - k^2 \Rightarrow r = \sqrt{\dfrac{5 + 2\sqrt{5}}{15}}\,R$.

b) Vì $\widehat{OAM} = \widehat{OGA} = 90^\circ$ nên $\triangle OAM \sim \triangle OGA$ (g-g) $\Rightarrow \dfrac{OA}{OM} = \dfrac{OG}{OA} \Rightarrow r R_0 = R^2$. Từ đó

$$R = \frac{r}{R}\,R_0 = \sqrt{\frac{5 + 2\sqrt{5}}{15}}\,R_0, \qquad r = \sqrt{\frac{5 + 2\sqrt{5}}{15}}\,R = \frac{5 + 2\sqrt{5}}{15}\,R_0.$$

Từ $k_0^2 = R_0^2 - R^2$ có $k_0 = \sqrt{\dfrac{10 - 2\sqrt{5}}{15}}\,R_0$.

Cạnh $MN = c_0$ của ngũ giác đều nội tiếp đường tròn bán kính $AM = k_0$ là:

$$c_0 = \frac{\sqrt{10 - 2\sqrt{5}}\,k_0}{2} = \frac{\sqrt{15} - \sqrt{3}}{3}\,R_0.$$

Xin gửi tặng phẩm cho bạn Đỗ Văn Hà (11E, THPT Giao Thủy B, Giao Thủy, Nam Định) đã tính đúng nhưng chưa gọn.
