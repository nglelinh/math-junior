---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 107 – Đề bài toán 109)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-107-109"
section: "Nhiều cách giải cho một bài toán"
author: "La Đại Cương – Khánh Bình – Ngô Văn Thái"
issue: 587
month: 5
year: 2026
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/587/nhieu-cach-giai-cho-mot-bai-toan-107-109/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 107

**Bài toán 107.** *Cho tam giác $$ABC$$ vuông tại $$A$$ và có $$\widehat{B} = 60^\circ$$. Gọi $$M$$ là trung điểm của cạnh $$BC$$. Trên các cạnh $$AB, AC$$ lần lượt lấy các điểm $$P, Q$$. Chứng minh rằng $$\widehat{PMQ} = 90^\circ$$ khi và chỉ khi $$BP + \sqrt{3}CQ = BC$$.*

*(Trích Ví dụ 4, trang 69, tập 1, Toán 10, Bộ sách Kết nối tri thức với cuộc sống).*

*Nhận xét.* Đây là một bài khá khó đối với học sinh, nhưng nếu phân tích thật tỉ mỉ thì ta có thể giải bài này bằng nhiều cách và qua đó học sinh có được nhiều kiến thức và kĩ năng quan trọng.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art11-fig01.svg' | relative_url }}" alt="Hình vẽ Bài toán 107 — Cách 1, 2, 3">
</figure>

**Cách 1.** *(Theo SGK Toán 10, bộ Kết nối tri thức với cuộc sống)*

Đặt $$MB = MC = a$$. Ta có:

$$\overrightarrow{MP} \cdot \overrightarrow{MQ} = 0 \Leftrightarrow (\overrightarrow{MB} + \overrightarrow{BP}) \cdot (\overrightarrow{MC} + \overrightarrow{CQ}) = 0 \Leftrightarrow \overrightarrow{MB} \cdot \overrightarrow{MC} + \overrightarrow{MB} \cdot \overrightarrow{CQ} + \overrightarrow{BP} \cdot \overrightarrow{MC} + \overrightarrow{BP} \cdot \overrightarrow{CQ} = 0.$$

Mặt khác ta có $$\overrightarrow{MB} \cdot \overrightarrow{MC} = a \cdot a \cdot \cos 180^\circ = -a^2$$; $$\overrightarrow{BP} \cdot \overrightarrow{CQ} = 0$$ vì $$BP \perp CQ$$; $$\overrightarrow{BP} \cdot \overrightarrow{MC} = PB \cdot a \cdot \cos 60^\circ = \dfrac{a}{2}PB$$; $$\overrightarrow{MB} \cdot \overrightarrow{CQ} = a \cdot CQ \cdot \cos 30^\circ = \dfrac{\sqrt{3}a}{2}CQ$$.

Suy ra $$-a^2 + \dfrac{\sqrt{3}a}{2}CQ + \dfrac{a}{2}PB + 0 = 0 \Leftrightarrow PB + \sqrt{3}CQ = 2a = BC$$ (đpcm).

**Cách 2.** Rõ ràng ta có $$BC = 2AB$$ và $$BC = \dfrac{2}{\sqrt{3}}AC$$. Đặt $$\overrightarrow{PB} = x\overrightarrow{AB}$$, $$\overrightarrow{QC} = y\overrightarrow{AC}$$ với $$0 < x, y < 1$$. Khi đó:

$$x = \frac{PB}{AB} = \frac{2PB}{BC}; \qquad y = \frac{QC}{AC} = \frac{2QC}{\sqrt{3}BC} \quad (1).$$

Mặt khác ta có:

$$\overrightarrow{MP} = \overrightarrow{AP} - \overrightarrow{AM} = (1 - x)\overrightarrow{AB} - \frac{\overrightarrow{AB} + \overrightarrow{AC}}{2} = \frac{1 - 2x}{2}\overrightarrow{AB} - \frac{1}{2}\overrightarrow{AC};$$

$$\overrightarrow{MQ} = \overrightarrow{AQ} - \overrightarrow{AM} = (1 - y)\overrightarrow{AC} - \frac{\overrightarrow{AB} + \overrightarrow{AC}}{2} = -\frac{1}{2}\overrightarrow{AB} + \frac{1 - 2y}{2}\overrightarrow{AC}.$$

Vì $$\overrightarrow{MP} \cdot \overrightarrow{MQ} = 0$$ và $$\overrightarrow{AB} \cdot \overrightarrow{AC} = 0$$ nên ta có:

$$\frac{2x - 1}{4}AB^2 + \frac{2y - 1}{4}AC^2 = 0 \Leftrightarrow \frac{2x - 1}{4} \cdot \frac{BC^2}{4} + \frac{2y - 1}{4} \cdot \frac{3BC^2}{4} = 0 \Leftrightarrow (2x - 1) + 3(2y - 1) = 0 \Leftrightarrow x + 3y = 2 \quad (2).$$

Thay $$(1)$$ vào $$(2)$$ ta được $$\dfrac{2PB}{BC} + 3 \cdot \dfrac{2QC}{\sqrt{3}BC} = 2 \Leftrightarrow PB + \sqrt{3}QC = BC$$ (đpcm).

**Cách 3.** Không mất tính tổng quát, giả sử $$AB = 1$$, khi đó $$AC = \sqrt{3}$$. Chọn hệ trục $$Oxy$$ với $$A(0; 0)$$, $$B(0; 1)$$, $$C(\sqrt{3}; 0)$$, $$M\left(\dfrac{\sqrt{3}}{2}; \dfrac{1}{2}\right)$$. Đặt $$P(0; p)$$ và $$Q(q; 0)$$ với $$0 < p < 1$$, $$0 < q < \sqrt{3}$$. Lưu ý $$PB = 1 - p$$ và $$CQ = \sqrt{3} - q$$. Vì $$\overrightarrow{MP} \cdot \overrightarrow{MQ} = 0$$ nên suy ra:

$$\frac{-\sqrt{3}}{2}\left(q - \frac{\sqrt{3}}{2}\right) + \left(p - \frac{1}{2}\right) \cdot \frac{-1}{2} = 0 \Leftrightarrow \sqrt{3}q + p = 2 \Leftrightarrow \sqrt{3}(\sqrt{3} - CQ) + (1 - PB) = 2 \Leftrightarrow PB + \sqrt{3}CQ = 2 = BC \text{ (đpcm)}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art11-fig02.svg' | relative_url }}" alt="Hình vẽ Bài toán 107 — Cách 4 và Cách 5">
</figure>

**Cách 4.** Gọi $$H, K$$ lần lượt là hình chiếu vuông góc của $$M$$ trên cạnh $$AB, AC$$. Ta có $$\widehat{PMH} = 90^\circ - \widehat{HMQ} = \widehat{QMK}$$. Chứng tỏ $$\triangle PHM \sim \triangle QKM$$. Suy ra $$\dfrac{PH}{QK} = \dfrac{HM}{MK} = \dfrac{AC}{AB} = \tan 60^\circ = \sqrt{3}$$. Từ đây suy ra:

$$PH = \sqrt{3}QK \Leftrightarrow \frac{AB}{2} - BP = \sqrt{3}\left(QC - \frac{AC}{2}\right) \Leftrightarrow BP + \sqrt{3}QC = \frac{1}{2}(AB + \sqrt{3}AC) = \frac{1}{2}\left(\frac{BC}{2} + \sqrt{3} \cdot \frac{\sqrt{3}BC}{2}\right) = BC \text{ (đpcm)}.$$

**Cách 5.** Đặt $$\widehat{CMQ} = x$$ thì $$\widehat{BMP} = 90^\circ - x$$. Theo định lí sin, ta có:

$$CQ = \frac{MC\sin x}{\sin(150^\circ - x)} = \frac{BC\sin x}{2\sin(150^\circ - x)}; \qquad BP = \frac{MB\cos x}{\sin(30^\circ + x)} = \frac{BC\cos x}{2\sin(30^\circ + x)}.$$

Khi đó suy ra:

$$BP + \sqrt{3}CQ = BC\left[\frac{\cos x}{2\sin(30^\circ + x)} + \frac{\sqrt{3}\sin x}{2\sin(150^\circ - x)}\right].$$

Để giải quyết trọn vẹn bài toán, ta chỉ cần chứng minh $$\dfrac{\cos x}{2\sin(30^\circ + x)} + \dfrac{\sqrt{3}\sin x}{2\sin(150^\circ - x)} = 1$$ $$(*)$$. Đẳng thức $$(*)$$ đúng vì:

$$\text{VT}(*) = \frac{\cos x}{\cos x + \sqrt{3}\sin x} + \frac{\sqrt{3}\sin x}{\cos x + \sqrt{3}\sin x} = 1 = \text{VP}(*).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/587/figures/art11-fig03.svg' | relative_url }}" alt="Hình vẽ Bài toán 107 — Cách 6 và Cách 7">
</figure>

**Cách 6.** Gọi $$E$$ là giao điểm của đường tròn ngoại tiếp tứ giác $$AQMP$$ với cạnh $$BC$$ ($$E$$ khác $$M$$). Khi đó theo tính chất phương tích ta có:

$$BP \cdot BA = BE \cdot BM = BE \cdot \frac{BC}{2} \quad (1) \qquad \text{và} \qquad CQ \cdot CA = CE \cdot CM = CE \cdot \frac{BC}{2} \quad (2).$$

Từ $$(1)$$ và $$(2)$$ suy ra:

$$BP \cdot BA + CQ \cdot CA = (BE + CE)\frac{BC}{2} \Leftrightarrow BP \cdot \frac{BC}{2} + CQ \cdot \frac{\sqrt{3}BC}{2} = BC \cdot \frac{BC}{2} \Leftrightarrow BP + \sqrt{3}CQ = BC \text{ (đpcm)}.$$

**Cách 7.** Gọi $$(C)$$ là đường tròn ngoại tiếp tứ giác $$APMQ$$. Dựng điểm $$P'$$ thuộc cạnh $$BC$$ sao cho $$PP' \parallel AM$$. Vì $$APP'M$$ là hình thang cân nên $$P'$$ cũng thuộc đường tròn $$(C)$$. Suy ra $$\widehat{QP'M} = \widehat{QAM} = \widehat{QCM} = 30^\circ$$. Do đó $$\triangle P'QC$$ cân tại $$Q$$ và $$\widehat{P'QC} = 120^\circ$$, suy ra $$\widehat{BP'P} = 60^\circ$$ hay $$\triangle BPP'$$ đều. Do đó $$BP = BP'$$. Mặt khác, theo định lí côsin, ta có:

$$P'C = \sqrt{P'Q^2 + CQ^2 - 2P'Q \cdot CQ\cos 120^\circ} = \sqrt{3}CQ.$$

Suy ra $$BC = BP' + P'C = BP + \sqrt{3}CQ$$ (đpcm).

*La Đại Cương (GV THPT Cam Lộ, Quảng Trị)*

*Nhận xét.* Kỳ này bạn Nguyễn Hùng Cường (An Nhơn, Gia Lai) đóng góp $$2$$ cách giải giống với tác giả bài toán; bạn Vũ Đức Duy (phường Bình Lợi Trung, TP. Hồ Chí Minh) đóng góp $$1$$ cách giải mới bằng phương pháp hình học thuần túy.

*Khánh Bình (Hà Nội)*

## Đề Bài toán 109

*Mời các bạn gửi lời giải Bài toán 109 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30/6/2026.*

**Bài toán 109.** *Gọi $$a, b, c$$ là độ dài ba cạnh của một tam giác. Chứng minh rằng:*

$$\frac{a}{b + c - a} + \frac{b}{c + a - b} + \frac{c}{a + b - c} \ge 3.$$

*Ngô Văn Thái (Hưng Yên)*
