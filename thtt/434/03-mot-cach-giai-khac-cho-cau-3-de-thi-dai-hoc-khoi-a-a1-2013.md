---
layout: thtt_article
title: "Một cách giải khác cho Câu 3 Đề thi tuyển sinh Đại học khối A – A₁ năm 2013"
slug: "03-mot-cach-giai-khac-cho-cau-3-de-thi-dai-hoc-khoi-a-a1-2013"
section: "Chuẩn bị thi vào Đại học"
author: "Cao Ngọc Toản (GV THPT Tam Giang, Phong Điền, Thừa Thiên – Huế)"
issue: 434
month: "8"
year: 2013
magazine_pages: "6"
pages: "6"
lang: vi
permalink: /thtt/434/03-mot-cach-giai-khac-cho-cau-3-de-thi-dai-hoc-khoi-a-a1-2013/
---

Trong đề thi tuyển sinh Đại học năm 2013 Khối A–A₁ có Câu 3:

*Giải hệ phương trình*

$$\begin{cases} \sqrt{x+1} + \sqrt[4]{x-1} - \sqrt{y^4+2} = y \quad (1) \\ x^2 + 2x(y-1) + y^2 - 6y + 1 = 0 \quad (2) \end{cases} \quad (x, y \in \mathbb{R}).$$

Đáp án Bộ Giáo dục và Đào tạo trong lời giải có sử dụng công cụ đạo hàm. Sau đây là hướng giải khác chỉ dùng kiến thức của THCS.

ĐK $x \ge 1$.

PT (2) $\Leftrightarrow 4y = (x + y - 1)^2$ nên $y \ge 0$.

PT (1) $\Leftrightarrow \sqrt{x+1} - \sqrt{y^4+2} = \sqrt[4]{y^4} - \sqrt[4]{x-1}$

$$\Leftrightarrow \frac{x + 1 - y^4 - 2}{\sqrt{x+1} + \sqrt{y^4+2}} = \frac{y^4 - x + 1}{(\sqrt{y^4} + \sqrt{x-1})(\sqrt[4]{y^4} + \sqrt[4]{x-1})}$$

$$\Leftrightarrow (y^4 - x + 1)\left(\frac{1}{(\sqrt{y^4} + \sqrt{x-1})(\sqrt[4]{y^4} + \sqrt[4]{x-1})} + \frac{1}{\sqrt{x+1} + \sqrt{y^4+2}}\right) = 0 \Leftrightarrow x = y^4 + 1,$$

vì $\dfrac{1}{(\sqrt{y^4} + \sqrt{x-1})(\sqrt[4]{y^4} + \sqrt[4]{x-1})} + \dfrac{1}{\sqrt{x+1} + \sqrt{y^4+2}} > 0$.

Thay $x = y^4 + 1$ vào $4y = (x + y - 1)^2$ ta có

$$4y = (y^4 + y)^2 \Leftrightarrow \left[\begin{aligned} &y = 0 \\ &y^7 + 2y^4 + y = 4 \quad (3) \end{aligned}\right.$$

- Nếu $0 < y < 1$ thì $y^7 + 2y^4 + y < 4 \Rightarrow$ PT (3) vô nghiệm.
- Nếu $y > 1$ thì $y^7 + 2y^4 + y > 4 \Rightarrow$ PT (3) vô nghiệm.

Với $y = 1$ là nghiệm duy nhất của PT (3).

Khi $y = 0 \Rightarrow x = 1$; khi $y = 1 \Rightarrow x = 2$. Vậy hệ PT có hai nghiệm $(x; y)$ là $(1; 0)$, $(2; 1)$. $\blacksquare$
