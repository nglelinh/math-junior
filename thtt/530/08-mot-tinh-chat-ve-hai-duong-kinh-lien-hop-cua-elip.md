---
layout: thtt_article
title: "Một tính chất về hai đường kính liên hợp của elip"
slug: "08-mot-tinh-chat-ve-hai-duong-kinh-lien-hop-cua-elip"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Bá Trình (TP. Hồ Chí Minh)"
issue: 530
month: 8
year: 2021
magazine_pages: "40–41"
pages: "40–41"
lang: vi
permalink: /thtt/530/08-mot-tinh-chat-ve-hai-duong-kinh-lien-hop-cua-elip/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-ban-doc-tim-toi.webp' | relative_url }}" alt="Biểu trưng mục Bạn đọc tìm tòi">
</figure>

**Phát biểu tính chất.** *Diện tích của hình bình hành nội tiếp trong elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ lớn nhất khi hình bình hành có hai đường chéo là hai đường kính liên hợp của elip và diện tích đó bằng $2ab$.*

## Cách chứng minh bằng phương pháp cực trị

Xét hình bình hành $MNPQ$ bất kỳ nội tiếp trong elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Nhắc lại rằng hai đường kính của elip gọi là *liên hợp* nếu mỗi đường kính chia đôi những dây song song với đường kính còn lại; hai đường kính $y = k_1x$ và $y = k_2x$ liên hợp khi và chỉ khi $k_1k_2 = -\frac{b^2}{a^2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/figures/fig-08-1.svg' | relative_url }}" alt="Hình bình hành MNPQ nội tiếp trong elip">
  <figcaption>Hình bình hành $MNPQ$ nội tiếp trong elip với hai đường kính $MP$ và $NQ$</figcaption>
</figure>

Xét đường kính $MP$ cố định có phương trình $y = kx$ và đường kính $NQ$ quay quanh tâm $O$ có phương trình $y = tx$. Từ giao điểm của elip với $y = kx$ và $y = tx$, ta tìm được:
$$x_M^2 = \frac{a^2b^2}{a^2k^2 + b^2}, \quad y_M^2 = \frac{a^2b^2k^2}{a^2k^2 + b^2}; \qquad x_N^2 = \frac{a^2b^2}{a^2t^2 + b^2}, \quad y_N^2 = \frac{a^2b^2t^2}{a^2t^2 + b^2}.$$

Đặt $\alpha$ là góc giữa $OM$ và $ON$, $S$ là diện tích $\triangle OMN$. Ta có:
$$S^2 = \frac{1}{4}OM^2 \cdot ON^2 \sin^2\alpha \quad (1).$$
Tính từng thừa số:
$$OM^2 = \frac{a^2b^2(1+k^2)}{a^2k^2+b^2} \quad (2), \qquad ON^2 = \frac{a^2b^2(1+t^2)}{a^2t^2+b^2} \quad (3).$$
Vì $\tan\alpha = \frac{t-k}{1+kt}$ nên:
$$\sin^2\alpha = \frac{\tan^2\alpha}{1+\tan^2\alpha} = \frac{(t-k)^2}{(1+kt)^2 + (t-k)^2} = \frac{(t-k)^2}{(1+k^2)(1+t^2)} \quad (4).$$
Từ $(1), (2), (3), (4)$ suy ra:
$$S^2 = \frac{1}{4} \cdot \frac{a^4b^4}{a^2k^2 + b^2} \cdot \frac{(t-k)^2}{a^2t^2 + b^2} \quad (5).$$

Vì $S_{MNPQ} = 4S_{\triangle OMN}$ và $k$ cố định nên $S_{MNPQ}$ lớn nhất khi hàm $y(t) = \frac{(t-k)^2}{a^2t^2 + b^2}$ đạt giá trị lớn nhất. Lấy đạo hàm:
$$y'(t) = \frac{2(t-k)(a^2kt + b^2)}{(a^2t^2 + b^2)^2} = 0 \Leftrightarrow t = k \text{ hoặc } t = -\frac{b^2}{a^2k}.$$

- **Trường hợp $k \ne 0$:** Lập bảng biến thiên cho cả hai trường hợp $k > 0$ và $k < 0$ (giới hạn tại $\pm\infty$ là $\frac{1}{a^2}$, đạt cực tiểu $0$ tại $t = k$, đạt cực đại tại $t = -\frac{b^2}{a^2k}$). Giá trị cực đại là:
$$y_{\text{CĐ}} = \frac{a^2k^2 + b^2}{a^2b^2} > \frac{1}{a^2}.$$
Do đó $y$ đạt giá trị lớn nhất trên $\mathbb{R}$ tại $t = -\frac{b^2}{a^2k} \Leftrightarrow kt = -\frac{b^2}{a^2}$, tức $MP$ và $NQ$ là hai đường kính liên hợp. Thay vào $(5)$ được:
$$\max S^2 = \frac{1}{4} \cdot \frac{a^4b^4}{a^2k^2+b^2} \cdot \frac{a^2k^2+b^2}{a^2b^2} = \frac{1}{4}a^2b^2 \Rightarrow \max S_{MNPQ} = 4 \cdot \frac{1}{2}ab = 2ab.$$
- **Trường hợp $k = 0$:** Hai đường kính $MP$ và $NQ$ nằm trên hai trục tọa độ, $MNPQ$ là hình thoi có hai đường chéo dài $2a, 2b$ và diện tích bằng $2ab$.

Vậy tính chất được chứng minh với mọi $k$.
