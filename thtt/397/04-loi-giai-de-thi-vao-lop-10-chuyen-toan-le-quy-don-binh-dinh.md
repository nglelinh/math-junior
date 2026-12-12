---
layout: thtt_article
title: "Lời giải đề thi vào lớp 10 chuyên Toán Trường THPT chuyên Lê Quý Đôn, Bình Định, năm học 2009 – 2010"
slug: "04-loi-giai-de-thi-vao-lop-10-chuyen-toan-le-quy-don-binh-dinh"
section: "Tuyển sinh vào lớp 10"
author: "Bùi Văn Chi (GV THCS Lê Lợi, TP. Quy Nhơn, Bình Định) giới thiệu"
issue: 397
month: "07"
year: 2010
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/397/04-loi-giai-de-thi-vao-lop-10-chuyen-toan-le-quy-don-binh-dinh/
---

*(Đề thi đã đăng trên THTT số 396, tháng 6 năm 2010 — bản in ghi nhầm là số 366)*

**Bài 1.** Theo BĐT tam giác, ta có $0 < a < b + c \Rightarrow a(a+b+c) < 2a(b+c) \Rightarrow \dfrac{a}{b+c} < \dfrac{2a}{a+b+c}$.

Tương tự: $\dfrac{b}{c+a} < \dfrac{2b}{a+b+c}$; $\dfrac{c}{a+b} < \dfrac{2c}{a+b+c}$.

Cộng theo vế ba BĐT trên, ta được

$$\frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} < \frac{2(a+b+c)}{a+b+c} = 2.$$

Mặt khác, từ BĐT quen thuộc $(x+y+z)\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) \ge 9$ với $x > 0, y > 0, z > 0$, ta có

$$2(a+b+c)\left(\frac{1}{a+b} + \frac{1}{b+c} + \frac{1}{c+a}\right) \ge 9 \Leftrightarrow (a+b+c)\left(\frac{1}{a+b} + \frac{1}{b+c} + \frac{1}{c+a}\right) \ge \frac{9}{2}$$

$$\Leftrightarrow 1 + \frac{c}{a+b} + 1 + \frac{a}{b+c} + 1 + \frac{b}{c+a} \ge \frac{9}{2} \Leftrightarrow \frac{a}{b+c} + \frac{b}{c+a} + \frac{c}{a+b} \ge \frac{9}{2} - 3 = \frac{3}{2} > 1.$$

**Bài 2.** Điều kiện $x \ne m, x \ne n, x \ne p$. Khi đó PT đã cho tương đương với

$$(x-n)(x-p) + (x-m)(x-p) + (x-m)(x-n) = 0$$

$$\Leftrightarrow 3x^2 - 2x(m+n+p) + mn + np + mp = 0. \tag{1}$$

Coi (1) là PT ẩn $x$, ta có

$$\Delta = 4(m+n+p)^2 - 12(mn + np + mp) = 2\left[(m-n)^2 + (n-p)^2 + (p-m)^2\right] > 0$$

(vì $m, n, p$ phân biệt). Vậy PT (1) luôn có hai nghiệm phân biệt (dễ thấy các nghiệm đó khác $m, n, p$). Do đó PT đã cho có hai nghiệm phân biệt.

**Bài 3.** Từ BĐT Cauchy cho các số dương, ta có $2\sqrt{n(n+1)} \le 2n + 1$. Suy ra

$$\frac{1}{(2n+1)(\sqrt{n} + \sqrt{n+1})} < \frac{1}{2(\sqrt{n} + \sqrt{n+1})\sqrt{n(n+1)}} = \frac{1}{2}\cdot\frac{\sqrt{n+1}-\sqrt{n}}{(n+1-n)\sqrt{n(n+1)}} = \frac{1}{2}\left(\frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}\right). \tag{1}$$

Áp dụng (1) cho từng số hạng của $S_n$, suy ra

$$S_n < \frac{1}{2}\left(\frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \cdots + \frac{1}{\sqrt{n}} - \frac{1}{\sqrt{n+1}}\right) = \frac{1}{2}\left(1 - \frac{1}{\sqrt{n+1}}\right) < \frac{1}{2} \quad \text{(đpcm)}.$$

**Bài 4.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/figures/04-bai-4-phan-giac.svg' | relative_url }}" alt="Hình vẽ Bài 4 — Tam giác ABC nội tiếp đường tròn (O), phân giác AD cắt (O) tại E">
  <figcaption>Hình vẽ Bài 4</figcaption>
</figure>

a) Từ giả thiết ta có $\widehat{BAE} = \widehat{EAC}$. Suy ra $\triangle ABD \sim \triangle AEC \Rightarrow \dfrac{AD}{AC} = \dfrac{AB}{AE} \Leftrightarrow AD\cdot AE = AB\cdot AC$.

Mặt khác, từ $\triangle ABD \sim \triangle CED \Rightarrow \dfrac{BD}{DE} = \dfrac{DA}{DC} \Leftrightarrow BD\cdot DC = DA\cdot DE$.

Từ đó $AB\cdot AC - BD\cdot DC = AD\cdot AE - DA\cdot DE = AD(AE - DE) = AD^2$. Vậy $AD^2 = AB\cdot AC - DB\cdot DC$.

b) Theo tính chất đường phân giác, ta có

$$\frac{DB}{AB} = \frac{DC}{AC} \Leftrightarrow \frac{DB}{c} = \frac{DC}{b} = \frac{DB+DC}{c+b} = \frac{BC}{c+b} = \frac{a}{c+b}.$$

Suy ra $DB\cdot DC = \left(\dfrac{a}{b+c}\right)^2 bc$. Theo câu a) ta có

$$AD^2 = AB\cdot AC - DB\cdot DC = bc - \left(\frac{a}{b+c}\right)^2 bc = bc\left(1 - \frac{a}{b+c}\right)\left(1 + \frac{a}{b+c}\right) = bc\cdot\frac{(b+c-a)(b+c+a)}{(b+c)^2}.$$

Vậy $AD = \dfrac{\sqrt{bc(b+c-a)(b+c+a)}}{b+c}$. $\square$

**Bài 5.** Vì $m, n \in \mathbb{N}^*$ nên $m \ne n\sqrt{2}$, hay $m^2 \ne 2n^2 \Rightarrow |m^2 - 2n^2| \ge 1$. Suy ra

$$\left|\frac{m}{n} - \sqrt{2}\right| = \frac{|m - n\sqrt{2}|}{n} = \frac{|m^2 - 2n^2|}{n(m + n\sqrt{2})} \ge \frac{1}{n(m + n\sqrt{2})}. \tag{1}$$

Giả sử tồn tại $m, n \in \mathbb{N}^*$ sao cho

$$\left|\frac{m}{n} - \sqrt{2}\right| < \frac{1}{n^2(\sqrt{3} + \sqrt{2})}. \tag{2}$$

Khi đó $\dfrac{m}{n} - \sqrt{2} \le \left|\dfrac{m}{n} - \sqrt{2}\right| < \dfrac{\sqrt{3} - \sqrt{2}}{n^2}$. Suy ra $mn - n^2\sqrt{2} < \sqrt{3} - \sqrt{2}$, hay $mn + n^2\sqrt{2} < 2n^2\sqrt{2} + \sqrt{3} - \sqrt{2}$.

Vậy

$$n(m + n\sqrt{2}) < n^2(\sqrt{2} + \sqrt{3}) + (n^2 - 1)(\sqrt{2} - \sqrt{3}) \le n^2(\sqrt{2} + \sqrt{3}).$$

Do đó

$$\frac{1}{n(m + n\sqrt{2})} > \frac{1}{n^2(\sqrt{2} + \sqrt{3})}. \tag{3}$$

Từ (1) và (3) suy ra $\left|\dfrac{m}{n} - \sqrt{2}\right| > \dfrac{1}{n^2(\sqrt{3} + \sqrt{2})}$, mâu thuẫn với (2). Vậy không tồn tại $m, n \in \mathbb{N}^*$ thoả mãn (2). Suy ra điều phải chứng minh.
