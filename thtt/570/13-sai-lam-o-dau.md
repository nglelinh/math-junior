---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp kỳ 566 – Kết quả nào?)"
slug: "sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Kihivi – Nguyễn Văn Xá"
issue: 570
month: 12
year: 2024
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/570/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/570/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Kết quả đã đúng chưa
*(Đề đăng trên TH&TT số 566, tháng 8 năm 2024)*

**Phân tích sai lầm.** Kết quả không đúng: lời giải ở mỗi trường hợp khi tìm được $m$ đã không kiểm tra đường thẳng $(d)$ có cắt các đoạn thẳng $OB$ (Trường hợp 1) và cắt đoạn $OA$ (Trường hợp 2) hay không!

**Lời giải cần bổ sung như sau:**
Với $m = -\dfrac{1}{4}$ thì tung độ điểm $C$ là $\dfrac{3}{2} \notin [-3; 0]$ nên $m = -\dfrac{1}{4}$ (loại). Với $m = 2$ thì hoành độ điểm $D$ là $\dfrac{3}{2} \in [0; 6] \Rightarrow m = 2$ (thỏa mãn).

*Có thể không cần xét 2 trường hợp khi đưa ra nhận xét sau:*
Ta có $S_{OAB} = \dfrac{1}{2}OA \cdot OB = \dfrac{1}{2} \cdot 6 \cdot 3 = 9$; $S_{OAM} = \dfrac{1}{2} \cdot 2 \cdot 6 = 6 > \dfrac{9}{2} = \dfrac{1}{2}S_{OAB}$, nên đường thẳng $(d)$ chia tam giác $OAB$ thành hai phần có diện tích bằng nhau thì đường thẳng $(d)$ cắt đoạn $OA$ tại $C\left(\dfrac{2m + 2}{m + 2}; 0\right)$. Khi đó:
$$S_{AMC} = \frac{1}{2}S_{OAB} = \frac{9}{2} \Leftrightarrow \frac{1}{2} \cdot 2 \cdot AC = \frac{9}{2} \Leftrightarrow AC = \frac{9}{2} \Leftrightarrow 6 - \frac{2m + 2}{m + 2} = \frac{9}{2} \Leftrightarrow m = 2.$$
Với $m = 2$ thì hoành độ điểm $D$ là $\dfrac{3}{2} \in [0; 6]$ (điểm $D$ thuộc đoạn $OA$). Vậy $m = 2$.

*Nhận xét.* Rất tiếc là không có bạn nào phát hiện được sai lầm của lời giải đã cho. *— Kihivi*

---

### Kết quả nào?

**BÀI TOÁN.** *Cho $\cos\alpha = \dfrac{1}{3}$ với $-\dfrac{\pi}{2} < \alpha < 0$. Tính $\sin\left(2\alpha - \dfrac{\pi}{3}\right)$.*

**Lời giải của bạn Hà.** Vì $-\dfrac{\pi}{2} < \alpha < 0$ nên $\sin\alpha < 0$. Do đó $\sin\alpha = -\sqrt{1 - \cos^2\alpha} = -\dfrac{2\sqrt{2} }{3}$. Suy ra:
$$\sin 2\alpha = 2\sin\alpha\cos\alpha = 2 \cdot \left(-\frac{2\sqrt{2} }{3}\right) \cdot \frac{1}{3} = -\frac{4\sqrt{2} }{9}.$$
Ta lại có $\cos^2 2\alpha = 1 - \sin^2 2\alpha = 1 - \left(-\dfrac{4\sqrt{2} }{9}\right)^2 = \dfrac{49}{81}$. Vì $-\dfrac{\pi}{2} < \alpha < 0$ nên $-\pi < 2\alpha < 0$, dẫn tới $\cos 2\alpha \in (-1; 1)$. Do đó $\cos 2\alpha = \pm\dfrac{7}{9}$.
- Nếu $\cos 2\alpha = \dfrac{7}{9}$ thì $\sin\left(2\alpha - \dfrac{\pi}{3}\right) = \sin 2\alpha\cos\dfrac{\pi}{3} - \cos 2\alpha\sin\dfrac{\pi}{3} = -\dfrac{4\sqrt{2} + 7\sqrt{3} }{18}$.
- Nếu $\cos 2\alpha = -\dfrac{7}{9}$ thì $\sin\left(2\alpha - \dfrac{\pi}{3}\right) = -\dfrac{4\sqrt{2} - 7\sqrt{3} }{18}$.

Vậy $\sin\left(2\alpha - \dfrac{\pi}{3}\right) = -\dfrac{4\sqrt{2} + 7\sqrt{3} }{18}$ hoặc $\sin\left(2\alpha - \dfrac{\pi}{3}\right) = -\dfrac{4\sqrt{2} - 7\sqrt{3} }{18}$.

*Theo em, lời giải của bạn Hà có đúng không, vì sao?*

*— Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
