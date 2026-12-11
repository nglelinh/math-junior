---
layout: thtt_article
title: "Chứng minh một số công thức lượng giác bằng kiến thức tỉ số lượng giác của góc nhọn"
slug: "01-chung-minh-mot-so-cong-thuc-luong-giac"
section: "Dành cho các bạn Trung học cơ sở"
author: "An Sơn (Phú Thọ)"
issue: 239
month: "05"
year: 1997
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/239/01-chung-minh-mot-so-cong-thuc-luong-giac/
---

Ở lớp 8, các bạn đã biết một số tỉ số lượng giác của góc nhọn. Với vốn kiến thức nho nhỏ đó nếu để ý tìm tòi, sáng tạo, ta có thể xây dựng được cách chứng minh một số công thức lượng giác cơ bản. Các công thức này các bạn có thể tham khảo trong sách *Đại số và giải tích 11* với phương pháp chứng minh bằng vectơ. Trong bài này xin trình bày cách chứng minh các công thức lượng giác đó bằng cách sử dụng kiến thức tỉ số lượng giác ở lớp 8.

Bây giờ ta xét góc nhọn $xAz$ và trong góc nhọn này ta dựng tia $Ay$. Trên $Az$ lấy $B$ bất kì, từ $B$ hạ các đường vuông góc với $Ay, Ax$ với các giao điểm lần lượt là $C$ và $D$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-01-ti-so-luong-giac.svg' | relative_url }}" alt="Hình vẽ minh họa góc nhọn xAz, tia Ay và các đoạn thẳng vuông góc BC, BD">
  <figcaption>Hình vẽ dựng từ góc nhọn $xAz$ với tia $Ay$ nằm trong góc</figcaption>
</figure>

Gọi giao điểm của $BD$ và $Ay$ là $E$.

Đặt: $AB = c$; $AE = m$; $EC = l$; $AD = b$; $DE = p$; $EB = n$; $BC = a$;
$$\widehat{CAB} = \alpha; \quad \widehat{CAD} = \gamma; \quad \beta = \alpha + \gamma.$$

Ta có:
$$\triangle AED \sim \triangle BEC \text{ (g.g)} \Rightarrow \frac{a}{b} = \frac{l}{p} = \frac{n}{m} \quad \text{(I)}.$$

Từ (I) ta có:
$$ap = bl; \quad ml = np; \quad am = bn \quad \text{(II)}.$$

### 1. Chứng minh bốn công thức cộng cơ bản

**• Xét hiệu sau:**
$$S = \cos(\beta - \alpha) - (\cos\beta \cos\alpha + \sin\beta \sin\alpha).$$

Có: $\cos(\beta - \alpha) = \cos\gamma = \dfrac{b}{m}$,
$$\cos\beta \cos\alpha + \sin\beta \sin\alpha = \frac{b}{c} \cdot \frac{m + l}{c} + \frac{n + p}{c} \cdot \frac{a}{c}.$$

Suy ra:
$$S = \frac{b}{m} - \frac{b(m + l) + a(n + p)}{c^2} = \frac{bc^2 - bm^2 - bml - amn - amp}{mc^2}.$$

Có: $c^2 = a^2 + (m + l)^2 = a^2 + m^2 + 2ml + l^2$. Thay vào biểu thức của $S$ ta được:
$$\begin{aligned}
S &= \frac{ba^2 + bl^2 + 2bml + bm^2 - bm^2 - bml - amn - amp}{mc^2} \\
  &= \frac{b(n^2 - l^2) + bl^2 + bml - amn - amp}{mc^2} \quad (\text{do } a^2 = n^2 - l^2) \\
  &= \frac{bn^2 + bml - amn - amp}{mc^2} \\
  &= \frac{n(bn - am) + m(bl - ap)}{mc^2} = 0 \quad (\text{từ (II) suy ra}) \Rightarrow S = 0.
\end{aligned}$$

Vậy ta có:
$$\cos(\beta - \alpha) = \cos\beta \cos\alpha + \sin\beta \sin\alpha \tag{1}$$

**• Xét hiệu:**
$$P = \sin(\beta - \alpha) - (\sin\beta \cos\alpha - \cos\beta \sin\alpha).$$

Với cách làm tương tự ta cũng có:
$$\begin{aligned}
P &= \frac{p}{m} - \left[ \frac{n + p}{c} \cdot \frac{m + l}{c} - \frac{a}{c} \cdot \frac{b}{c} \right] \\
  &= \frac{c^2 p - lnm - pm^2 + abm - nm^2 - lpm}{mc^2} \\
  &= \frac{c^2 p - n^2 p - pm^2 - n(b^2 + p^2) - np^2 + b^2 n}{mc^2} \\
  &= \frac{p}{mc^2}(c^2 - m^2 - n^2 - 2np) \\
  &= \frac{p}{mc^2}\left[c^2 - (a^2 + l^2) - m^2 - 2ml\right] \\
  &= \frac{p}{mc^2}\left[c^2 - a^2 - (m + l)^2\right] = 0 \quad (\text{vì } c^2 = a^2 + (m + l)^2)
\end{aligned}$$
$$\Rightarrow P = 0.$$

Vậy ta có:
$$\sin(\beta - \alpha) = \sin\beta \cos\alpha - \cos\beta \sin\alpha \tag{2}$$

**• Bây giờ ta lại xét tiếp hiệu sau:**
$$Q = \cos(\alpha + \gamma) - (\cos\alpha \cos\gamma - \sin\alpha \sin\gamma).$$

Với cách làm tương tự ta cũng có:
$$Q = \frac{b}{c} - \left(\frac{m + l}{c} \cdot \frac{b}{m} - \frac{a}{c} \cdot \frac{p}{m}\right) = \frac{bm - bm - bl + ap}{mc} = 0 \quad (\text{theo (II): } bl = ap).$$
$$\Rightarrow Q = 0.$$

Vậy ta có:
$$\cos(\alpha + \gamma) = \cos\alpha \cos\gamma - \sin\alpha \sin\gamma \tag{3}$$

**• Ta lại xét tiếp hiệu sau:**
$$M = \sin(\alpha + \gamma) - (\sin\alpha \cos\gamma + \cos\alpha \sin\gamma).$$

Cũng biến đổi như trên ta có:
$$\begin{aligned}
M &= \frac{n + p}{c} - \left(\frac{a}{c} \cdot \frac{b}{m} + \frac{m + l}{c} \cdot \frac{p}{m}\right) \\
  &= \frac{mn + mp - ab - mp - lp}{mc} = \frac{mn - ab - lp}{mc} \\
  &= \frac{lp}{mc}\left(\frac{mn}{lp} - \frac{ab}{lp} - \frac{lp}{lp}\right) = \frac{lp}{mc}\left[\left(\frac{n}{l}\right)^2 - \left(\frac{a}{l}\right)^2 - \left(\frac{l}{l}\right)^2\right] \\
  &= \frac{lp\left[n^2 - (a^2 + l^2)\right]}{mcl^2} = 0 \quad (\text{do } n^2 = a^2 + l^2)
\end{aligned}$$
$$\Rightarrow M = 0.$$

*(Chú thích: trong bản in gốc ở bước áp chót in nhầm $\left(\frac{a}{b}\right)^2$, $a^2 + b^2$ và kết luận $\Rightarrow Q = 0$; theo tỉ lệ thức $\frac{a}{b} = \frac{l}{p}$ ta có $\frac{ab}{lp} = \left(\frac{a}{l}\right)^2$, nên tử số chứa $n^2 - (a^2 + l^2) = 0$ và suy ra $M = 0$.)*

Vậy ta có:
$$\sin(\alpha + \gamma) = \sin\alpha \cos\gamma + \cos\alpha \sin\gamma \tag{4}$$

### 2. Suy ra các công thức nhân đôi, nhân ba và biến đổi tổng thành tích

Với bốn công thức trên ta lại vận dụng để xét các trường hợp đặc biệt sau:

- Từ (3) nếu cho $\alpha = \gamma$ thì ta có:
$$\cos 2\alpha = \cos^2 \alpha - \sin^2 \alpha \quad (*)$$
Như ta đã biết $\sin^2 \alpha + \cos^2 \alpha = 1$, thay vào $(*)$ ta có:
$$\begin{cases} \cos 2\alpha = 1 - 2\sin^2 \alpha \\ \cos 2\alpha = 2\cos^2 \alpha - 1 \end{cases} \tag{5}$$

- Từ (4) nếu cho $\alpha = \gamma$ ta lại có:
$$\sin 2\alpha = 2\sin\alpha \cos\alpha \tag{6}$$

- Từ $(*)$ và (6) ta có:
$$\operatorname{tg} 2\alpha = \frac{\sin 2\alpha}{\cos 2\alpha} = \frac{2\sin\alpha \cos\alpha}{\cos^2\alpha - \sin^2\alpha} = \frac{2 \cdot \dfrac{\sin\alpha}{\cos\alpha}}{1 - \left(\dfrac{\sin^2\alpha}{\cos^2\alpha}\right)} = \frac{2\operatorname{tg}\alpha}{1 - \operatorname{tg}^2\alpha} \tag{7}$$

- Từ (3) nếu ta lại cho $2\alpha = \gamma$ thì ta có:
$$\begin{aligned}
\cos 3\alpha &= \cos\alpha \cos 2\alpha - \sin\alpha \sin 2\alpha \\
&= \cos\alpha\left[2\cos^2\alpha - 1 - 2\sin^2\alpha\right] \\
&= \cos\alpha\left[2\cos^2\alpha - 1 - 2(1 - \cos^2\alpha)\right] \\
&= \cos\alpha(4\cos^2\alpha - 3) = 4\cos^3\alpha - 3\cos\alpha
\end{aligned}$$
$$\Rightarrow \cos 3\alpha = 4\cos^3\alpha - 3\cos\alpha \tag{8}$$

Các bạn thấy đó, chỉ từ bốn công thức cơ bản ban đầu mà khi áp dụng vào các trường hợp đặc biệt lại cho ta thêm bốn công thức khác. Nhưng chưa hết, cũng từ bốn công thức ban đầu nếu chịu khó tìm tòi lượng biến đổi lại cho ta thêm các công thức sau (phần biến đổi này xin dành cho bạn đọc):

$$\sin 3\alpha = 3\sin\alpha - 4\sin^3\alpha \tag{9}$$

$$\operatorname{tg}\alpha + \operatorname{tg}\gamma = \frac{\sin(\alpha + \gamma)}{\cos\alpha \cos\gamma} \tag{10}$$

$$\operatorname{tg}\alpha - \operatorname{tg}\gamma = \frac{\sin(\alpha - \gamma)}{\cos\alpha \cos\gamma} \tag{11}$$

$$\operatorname{tg}(\alpha - \gamma) = \frac{\operatorname{tg}\alpha - \operatorname{tg}\gamma}{1 + \operatorname{tg}\alpha \operatorname{tg}\gamma} \tag{12}$$

$$\operatorname{tg}(\alpha + \gamma) = \frac{\operatorname{tg}\alpha + \operatorname{tg}\gamma}{1 - \operatorname{tg}\alpha \operatorname{tg}\gamma} \tag{13}$$

$$\cos\alpha + \cos\gamma = 2\cos\frac{\alpha + \gamma}{2}\cos\frac{\alpha - \gamma}{2} \tag{14}$$

$$\cos\alpha - \cos\gamma = -2\sin\frac{\alpha + \gamma}{2}\sin\frac{\alpha - \gamma}{2} \tag{15}$$

$$\sin\alpha + \sin\gamma = 2\sin\frac{\alpha + \gamma}{2}\cos\frac{\alpha - \gamma}{2} \tag{16}$$

$$\sin\alpha - \sin\gamma = 2\cos\frac{\alpha + \gamma}{2}\sin\frac{\alpha - \gamma}{2} \tag{17}$$
