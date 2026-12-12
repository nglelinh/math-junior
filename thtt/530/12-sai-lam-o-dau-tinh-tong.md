---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp Đáp án nào! & Tính tổng!"
slug: "12-sai-lam-o-dau-tinh-tong"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 530
month: 8
year: 2021
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/530/12-sai-lam-o-dau-tinh-tong/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Biểu trưng mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Đáp án nào! (Đề đăng trên TH&TT số 526, tháng 4/2021)

**Phân tích.** Bạn Thành Trung sai ở chỗ áp dụng kết quả: cho đường tròn $(C)$ tâm $I$ bán kính $R$ và đường tròn $(C')$ tâm $I'$ bán kính $R'$, điểm $A \in (C), B \in (C')$ thì $AB_{\max} = II' + R + R'$ (điều này chỉ đúng khi $A, B$ độc lập). Trong bài toán này, $A$ và $B$ còn bị ràng buộc $OA \perp OB$ ($O$ là gốc tọa độ).

**Lời giải đúng (hình học).** Gọi $z_1 = x + yi$ ($x, y \in \mathbb{R}$) biểu diễn bởi $A(x; y)$, khi đó $z_2 = -y + xi$ biểu diễn bởi $B(-y; x)$. Từ $|z_1 + 1 - i| = 1$ suy ra $A$ thuộc đường tròn $(C)$ tâm $I(-1; 1)$, bán kính $R = 1$, và $|z_2 + 1 + i| = 1$ suy ra $B$ thuộc đường tròn $(C')$ tâm $I'(-1; -1)$, bán kính $R' = 1$. Vì $OA \perp OB$ nên:
$$|z_1 - z_2|^2 = AB^2 = OA^2 + OB^2 \le (OI + R)^2 + (OI' + R')^2 \le 2(\sqrt{2} + 1)^2 \Leftrightarrow |z_1 - z_2| \le 2 + \sqrt{2}.$$
Dấu bằng xảy ra khi đồng thời $OA = OI + R$ và $OB = OI' + R'$ (đạt được). Vậy $m = 2 + \sqrt{2}$, chọn đáp án **A**.

**Cách giải đại số.** Đặt $x = -1 + \sin t, y = 1 + \cos t$ ($t \in \mathbb{R}$), ta có:
$$|z_1 - z_2|^2 = (x+y)^2 + (y-x)^2 = 2(x^2 + y^2) = 2[3 - 2(\sin t - \cos t)] = 6 - 4\sqrt{2}\sin\left(t - \frac{\pi}{4}\right) \le 6 + 4\sqrt{2}.$$
Dấu bằng khi $t = -\frac{\pi}{4} \Rightarrow m = 2 + \sqrt{2}$. Chọn **A**.

*KIHIVI*

## Đề kỳ này: Tính tổng!

**Đề bài.** Cho cấp số nhân $(u_n)$ thỏa mãn $\begin{cases} u_{20} = 8u_{17} \\ u_1 + u_5 = 272. \end{cases}$ Tính tổng $S_{2021} = \frac{1}{u_1} + \frac{1}{u_2} + \dots + \frac{1}{u_{2021}}$.

**Lời giải của bạn Hải.** Gọi $u_1, q$ lần lượt là số hạng đầu tiên và công bội của cấp số nhân $(u_n)$, khi đó $u_n = u_1 q^{n-1}$ ($\forall n \in \mathbb{N}^*$). Từ giả thiết ta có hệ:
$$\begin{cases} u_1 q^{19} = 8u_1 q^{16} \\ u_1 + u_1 q^4 = 272 \end{cases} \Leftrightarrow \begin{cases} q^3 = 8 \\ u_1(1 + q^4) = 272 \end{cases} \Leftrightarrow \begin{cases} q = 2 \\ u_1 = 16. \end{cases}$$
Suy ra $u_n = 16 \cdot 2^{n-1}, \forall n \in \mathbb{N}^*$. Do đó:
$$S_{2021} = \frac{1}{16} + \frac{1}{16 \cdot 2^1} + \frac{1}{16 \cdot 2^2} + \dots + \frac{1}{16 \cdot 2^{2020}} = \frac{1}{16}\left(1 + \frac{1}{2^1} + \frac{1}{2^2} + \dots + \frac{1}{2^{2020}}\right).$$
Xét $P = 1 + \frac{1}{2^1} + \frac{1}{2^2} + \dots + \frac{1}{2^{2020}}$ là tổng $2021$ số hạng của cấp số nhân công bội $\frac{1}{2}$ nên:
$$P = \frac{1 - \left(\frac{1}{2}\right)^{2021}}{1 - \frac{1}{2}} = 2 - \frac{1}{2^{2020}} \Rightarrow S_{2021} = \frac{1}{16}\left(2 - \frac{1}{2^{2020}}\right) = \frac{2^{2021} - 1}{2^{2024}}.$$

*Bạn có tìm ra đáp số giống của bạn Hải không?*

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
