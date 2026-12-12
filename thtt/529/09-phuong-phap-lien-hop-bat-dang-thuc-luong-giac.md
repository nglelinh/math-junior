---
layout: thtt_article
title: "Phương pháp \"liên hợp\" trong bài toán chứng minh bất đẳng thức lượng giác"
slug: "09-phuong-phap-lien-hop-bat-dang-thuc-luong-giac"
section: "Phương pháp giải toán"
author: "Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)"
issue: 529
month: 7
year: 2021
magazine_pages: "34–36"
pages: "34–36"
lang: vi
permalink: /thtt/529/09-phuong-phap-lien-hop-bat-dang-thuc-luong-giac/
---

Nói đến phương pháp liên hợp thì chúng ta quá quen thuộc trong bài toán giải phương trình, bất phương trình,... Trong bài viết này tác giả giới thiệu một kỹ thuật mà ta tạm gọi là "liên hợp" đối với bài toán chứng minh bất đẳng thức lượng giác thông qua công thức biến đổi tổng thành tích quen thuộc sau:
$$\sin a + \sin b = 2\sin\frac{a + b}{2}\cos\frac{a - b}{2}.$$

Sau đây là một số thí dụ minh họa cho phương pháp.

**Thí dụ 1.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\frac{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}{\cos\frac{A - B}{2}\cos\frac{B - C}{2}\cos\frac{C - A}{2}} \le \frac{1}{8}.$$

**Chứng minh.** Ta có:
$$\text{BĐT} \Leftrightarrow \frac{8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}}{\cos\frac{A - B}{2}\cos\frac{B - C}{2}\cos\frac{C - A}{2}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}} \le 1$$
$$\Leftrightarrow (\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A) \ge 8\sin A\sin B\sin C.$$

Áp dụng BĐT Cauchy cho từng nhân tử ở vế trái sau đó nhân vế theo vế các BĐT cùng chiều ta có điều phải chứng minh.

**Thí dụ 2.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\cos\frac{A - B}{2} + \cos\frac{B - C}{2} + \cos\frac{C - A}{2} \ge 24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

**Chứng minh.**
$$\text{BĐT} \Leftrightarrow \frac{\cos\frac{A - B}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} + \frac{\cos\frac{B - C}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} + \frac{\cos\frac{C - A}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} \ge 24 \quad (1).$$

Xét:
$$\frac{\cos\frac{B - C}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = \frac{2\cos\frac{A}{2}\cos\frac{B - C}{2}}{2\cos\frac{A}{2}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = \frac{\sin B + \sin C}{\sin A\sin\frac{B}{2}\sin\frac{C}{2}}.$$

Tương tự cho các trường hợp còn lại, ta có:
$$(1) \Leftrightarrow \frac{\sin B + \sin C}{\sin A\sin\frac{B}{2}\sin\frac{C}{2}} + \frac{\sin C + \sin A}{\sin B\sin\frac{C}{2}\sin\frac{A}{2}} + \frac{\sin A + \sin B}{\sin C\sin\frac{A}{2}\sin\frac{B}{2}} \ge 24.$$

Áp dụng BĐT Cauchy cho vế trái ta có:
$$\text{VT} \ge 3\sqrt[3]{\frac{(\sin A + \sin B)(\sin B + \sin C)(\sin C + \sin A)}{\sin A\sin B\sin C\sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin^2\frac{C}{2}}} \ge 24 \text{ (đpcm)}.$$

**Thí dụ 3.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\cos^2\frac{A - B}{2} + \cos^2\frac{B - C}{2} + \cos^2\frac{C - A}{2} \ge 24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

**Chứng minh.** Chia hai vế cho $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$ ta được $(2)$. Xét:
$$\frac{\cos^2\frac{B - C}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = \frac{4\cos^2\frac{A}{2}\cos^2\frac{B - C}{2}}{4\cos^2\frac{A}{2}\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}} = \frac{\sin\frac{A}{2}(\sin B + \sin C)^2}{\sin^2 A\sin\frac{B}{2}\sin\frac{C}{2}}.$$

Tương tự cho các số hạng còn lại rồi áp dụng BĐT Cauchy cho $3$ số:
$$\text{VT} \ge 3\sqrt[3]{\frac{(\sin A + \sin B)^2(\sin B + \sin C)^2(\sin C + \sin A)^2}{\sin^2 A\sin^2 B\sin^2 C\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}} \ge 24 \text{ (đpcm)}.$$

**Thí dụ 4.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\frac{\sin\frac{A}{2}}{\cos\frac{B - C}{2}} + \frac{\sin\frac{B}{2}}{\cos\frac{C - A}{2}} + \frac{\sin\frac{C}{2}}{\cos\frac{A - B}{2}} \ge \frac{3}{2}.$$

**Chứng minh.** Ta có:
$$\frac{\sin\frac{A}{2}}{\cos\frac{B - C}{2}} = \frac{\cos\frac{B + C}{2}}{\cos\frac{B - C}{2}} = \frac{2\cos\frac{A}{2}\sin\frac{A}{2}}{2\cos\frac{A}{2}\cos\frac{B - C}{2}} = \frac{\sin A}{\sin B + \sin C}.$$

Tương tự cho các số hạng còn lại, BĐT trở thành BĐT Nesbitt quen thuộc:
$$\frac{\sin A}{\sin B + \sin C} + \frac{\sin B}{\sin C + \sin A} + \frac{\sin C}{\sin A + \sin B} \ge \frac{3}{2} \text{ (đpcm)}.$$

**Thí dụ 5.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\frac{\sin A\sin B}{\sin^2\frac{C}{2}} + \frac{\sin B\sin C}{\sin^2\frac{A}{2}} + \frac{\sin C\sin A}{\sin^2\frac{B}{2}} \ge 9.$$

**Chứng minh.** Ta có:
$$\frac{\sin B\sin C}{\sin^2\frac{A}{2}} = \frac{\cos(B - C) + \cos A}{2\sin^2\frac{A}{2}} = \frac{1 + \cos(B - C)}{2\sin^2\frac{A}{2}} - 1 = \frac{\cos^2\frac{B - C}{2}}{\sin^2\frac{A}{2}} - 1 = \frac{4\cos^2\frac{A}{2}\cos^2\frac{B - C}{2}}{4\cos^2\frac{A}{2}\sin^2\frac{A}{2}} - 1 = \left(\frac{\sin B + \sin C}{\sin A}\right)^2 - 1.$$

Tương tự cho hai số hạng còn lại. Theo BĐT Cauchy ta có:
$$\text{VT} = \left(\frac{\sin A + \sin B}{\sin C}\right)^2 + \left(\frac{\sin B + \sin C}{\sin A}\right)^2 + \left(\frac{\sin C + \sin A}{\sin B}\right)^2 - 3 \ge 9 \text{ (đpcm)}.$$

**Thí dụ 6.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$\frac{\cos\frac{B - C}{2}}{\sin^2\frac{A}{2}} + \frac{\cos\frac{C - A}{2}}{\sin^2\frac{B}{2}} + \frac{\cos\frac{A - B}{2}}{\sin^2\frac{C}{2}} \ge \frac{3}{\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}}.$$

**Chứng minh.** Nhân hai vế với $\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$, BĐT tương đương:
$$\frac{\sin\frac{B}{2}\sin\frac{C}{2}\cos\frac{B - C}{2}}{\sin\frac{A}{2}} + \frac{\sin\frac{C}{2}\sin\frac{A}{2}\cos\frac{C - A}{2}}{\sin\frac{B}{2}} + \frac{\sin\frac{A}{2}\sin\frac{B}{2}\cos\frac{A - B}{2}}{\sin\frac{C}{2}} \ge 3.$$
*(Ta biến đổi theo Thí dụ 5):*
$$\frac{\sin\frac{B}{2}\sin\frac{C}{2}\cos\frac{B - C}{2}}{\sin^2\frac{A}{2}} = \frac{\sin B\sin C}{4\sin^2\frac{A}{2}} + \frac{\sin^2\frac{B}{2}\sin^2\frac{C}{2}}{\sin^2\frac{A}{2}},$$
trong đó theo Thí dụ 5 thì $\dfrac{\sin B\sin C}{4\sin^2\frac{A}{2}} = \dfrac{1}{4}\left(\dfrac{\sin B + \sin C}{\sin A}\right)^2 - \dfrac{1}{4}$. Cộng ba đẳng thức tương tự và dùng $\dfrac{1}{4}\sum_{\text{cyc}}\left(\dfrac{\sin A + \sin B}{\sin C}\right)^2 \ge 3$ cùng $\sum_{\text{cyc}}\dfrac{\sin^2\frac{A}{2}\sin^2\frac{B}{2}}{\sin^2\frac{C}{2}} \ge \dfrac{3}{4}$ ta được $\text{VT} \ge 3$ (đpcm).

**Thí dụ 7.** *Chứng minh rằng với mọi tam giác $ABC$ ta có:*
$$P = \frac{\sin\frac{A}{2}\sin\frac{B}{2}}{\cos\frac{A - B}{2}} + \frac{\sin\frac{B}{2}\sin\frac{C}{2}}{\cos\frac{B - C}{2}} + \frac{\sin\frac{C}{2}\sin\frac{A}{2}}{\cos\frac{C - A}{2}} \le \frac{3}{4}.$$

**Chứng minh.** Ta có:
$$1 - \frac{2\sin\frac{B}{2}\sin\frac{C}{2}}{\cos\frac{B - C}{2}} = \frac{\cos\frac{B}{2}\cos\frac{C}{2} - \sin\frac{B}{2}\sin\frac{C}{2}}{\cos\frac{B - C}{2}} = \frac{\cos\frac{B + C}{2}}{\cos\frac{B - C}{2}} = \frac{2\cos\frac{A}{2}\sin\frac{A}{2}}{2\cos\frac{A}{2}\cos\frac{B - C}{2}} = \frac{\sin A}{\sin B + \sin C}.$$

Tương tự ta có:
$$3 - 2P = \frac{\sin A}{\sin B + \sin C} + \frac{\sin B}{\sin C + \sin A} + \frac{\sin C}{\sin A + \sin B} \ge \frac{3}{2} \Leftrightarrow P \le \frac{3}{4} \text{ (đpcm)}.$$

## Bài tập áp dụng cho phương pháp

Chứng minh rằng với mọi tam giác $ABC$ ta có:
1. $\cos^3\dfrac{A - B}{2} + \cos^3\dfrac{B - C}{2} + \cos^3\dfrac{C - A}{2} \ge 24\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2}$.
2. $\dfrac{\cos\frac{B - C}{2}}{\sin\frac{A}{2}} + \dfrac{\cos\frac{C - A}{2}}{\sin\frac{B}{2}} + \dfrac{\cos\frac{A - B}{2}}{\sin\frac{C}{2}} \ge 6$.
3. $\dfrac{\cos\frac{A - B}{2}}{\sin\frac{A}{2}\sin\frac{B}{2}} + \dfrac{\cos\frac{B - C}{2}}{\sin\frac{B}{2}\sin\frac{C}{2}} + \dfrac{\cos\frac{C - A}{2}}{\sin\frac{C}{2}\sin\frac{A}{2}} \ge 12$.
4. $\dfrac{\cos\frac{B - C}{2}}{\sin^n\frac{A}{2}} + \dfrac{\cos\frac{C - A}{2}}{\sin^n\frac{B}{2}} + \dfrac{\cos\frac{A - B}{2}}{\sin^n\frac{C}{2}} \ge 3\cdot 2^n\ (n \in \mathbb{Z}^+)$.
5. $\cos\dfrac{A - B}{2}\cos\dfrac{B - C}{2}\cos\dfrac{C - A}{2} \ge 64\sin^2\dfrac{A}{2}\sin^2\dfrac{B}{2}\sin^2\dfrac{C}{2}$.
6. $\cos\dfrac{A - B}{2}\cos\dfrac{B - C}{2}\cos\dfrac{C - A}{2} \ge 8^n\sin^n\dfrac{A}{2}\sin^n\dfrac{B}{2}\sin^n\dfrac{C}{2}\ (n \in \mathbb{Z}^+)$.
