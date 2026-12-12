---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay — Giải bài toán 68 & Đề bài toán 70"
slug: "11-du-lich-the-gioi-qua-cac-bai-toan-hay-68"
section: "Du lịch thế giới qua các bài toán hay"
author: "Như Hoàng & Khánh Hữu"
issue: 539
month: 5
year: 2022
magazine_pages: "46"
pages: "46"
lang: vi
permalink: /thtt/539/11-du-lich-the-gioi-qua-cac-bai-toan-hay-68/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-du-lich-the-gioi.webp' | relative_url }}" alt="Chuyên mục Du lịch thế giới qua các bài toán hay">
</figure>

## Giải Bài toán 68 (Iran MO, 1999, vòng 2)

**Bài toán 68.** *Giả sử $n(r)$ là số tất cả các điểm có tọa độ nguyên trên một đường tròn có bán kính $r > 1$. Chứng minh rằng*
$$n(r) < 6\sqrt[3]{\pi r^2}.$$

**Lời giải.** Xét đường tròn bán kính $r$ có chứa $n$ điểm có tọa độ nguyên trên đó. Vì $r > 1$ và $6\sqrt[3]{\pi r^2} > 8$ nên ta có thể giả sử $n > 8$.

Gọi $n$ điểm có tọa độ nguyên nói trên là $P_1, P_2, \dots, P_n$ nằm theo thứ tự ngược chiều kim đồng hồ. Do tổng số đo của các cung $\widehat{P_1P_3}, \widehat{P_2P_4}, \dots, \widehat{P_nP_2}$ bằng $4\pi$ nên tồn tại một cung $\widehat{P_iP_{i+2}}$ có số đo lớn nhất không quá $\dfrac{4\pi}{n}$; không mất tính tổng quát giả sử đó là cung $\widehat{P_1P_3}$.

Xét tam giác $ABC$ nội tiếp trong cung $\widehat{P_1P_3}$. Diện tích tam giác này lớn nhất khi $A, C$ trùng với hai đầu cung và $B$ là trung điểm của cung $\widehat{P_1P_3}$. Khi đó $\widehat{CAB} = \widehat{CBA} = \alpha \le \dfrac{\pi}{n}$, $\widehat{ACB} = 180^\circ - 2\alpha$. Gọi ba cạnh của $\triangle ABC$ là $a, b, c$, ta có:
$$S_{ABC} = \frac{abc}{4r} = \frac{(2r\sin A)(2r\sin B)(2r\sin C)}{4r} = \frac{2r\sin\alpha \cdot 2r\sin 2\alpha \cdot 2r\sin\alpha}{4r} \le \frac{2r\dfrac{\pi}{n} \cdot 2r\dfrac{\pi}{n} \cdot 2r\dfrac{2\pi}{n}}{4r} = \frac{4r^2\pi^3}{n^3}.$$
Vì $\triangle P_1P_2P_3$ nội tiếp trong cung $\widehat{P_1P_3}$ nên $S_{P_1P_2P_3} \le S_{ABC} \le \dfrac{4r^2\pi^3}{n^3}$.
Mặt khác, $P_1, P_2, P_3$ là các điểm có tọa độ nguyên nên theo định lý Pick ($S_{(P)} = I + \dfrac{1}{2}B - 1$), ta có $S_{P_1P_2P_3} \ge \dfrac{1}{2}$. Vì vậy:
$$\frac{1}{2} \le \frac{4r^2\pi^3}{n^3} \Rightarrow n^3 \le 8r^2\pi^3 \Rightarrow n \le 2\pi\sqrt[3]{r^2} < 6\sqrt[3]{\pi r^2} \quad (\text{đpcm}).$$

*Nhận xét:* Ghi nhận bạn Nguyễn Hùng Cường (Bình Định) giải đúng bài này.
*NHƯ HOÀNG*

## Bài tập đề nghị — Bài toán 70

Bạn đọc gửi lời giải về Tòa soạn trước ngày 30.6.2022.

**Bài toán 70.** *Cho dãy số nguyên không âm $a_1 < a_2 < \dots < a_k$ thỏa mãn:*
$$\frac{2^{289} + 1}{2^{17} + 1} = 2^{a_1} + 2^{a_2} + \dots + 2^{a_k}.$$
*Giá trị của $k$ là bao nhiêu?*

*KHÁNH HỮU (Hà Nội)*
