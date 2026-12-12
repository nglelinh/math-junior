---
layout: thtt_article
title: "Tổng quát hóa một đề toán hay"
slug: "06-tong-quat-hoa-mot-de-toan-hay"
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (GV trường chuyên KHTN, ĐHKHTN, ĐHQG Hà Nội)"
issue: 409
month: "07"
year: 2011
magazine_pages: "10–12"
pages: "10–12"
lang: vi
permalink: /thtt/409/06-tong-quat-hoa-mot-de-toan-hay/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

### 1. Mở đầu

Trong bài viết này chúng tôi xin đưa ra một hướng tiếp cận khác cho đề toán **T8/399** của Tạp chí Toán học và Tuổi trẻ số 399 tháng 9 năm 2010. Ta đã biết một bài toán quen thuộc trong tam giác là:

**Bài toán 1.** *Cho tam giác $ABC$ với trọng tâm $G$. Chứng minh rằng*

$$\mathcal{P}_{A/(GBC)} = \mathcal{P}_{B/(GCA)} = \mathcal{P}_{C/(GAB)}.$$

Trong đó, kí hiệu $(XYZ)$ chỉ đường tròn ngoại tiếp tam giác $XYZ$, kí hiệu $\mathcal{P}_{K/(XYZ)}$ chỉ phương tích của điểm $K$ đối với đường tròn $(XYZ)$. Các kí hiệu này sẽ dùng trong toàn bộ bài viết.

Trong bài toán **T8/399** chúng ta đã biết một tính chất đảo lại rất lí thú đó là:

**Bài toán 2.** *Cho tam giác $ABC$ và điểm $P$ không nằm trên các cạnh, không nằm trên đường tròn ngoại tiếp tam giác đó thỏa mãn hệ thức*

$$\mathcal{P}_{A/(PBC)} = \mathcal{P}_{B/(PCA)} = \mathcal{P}_{C/(PAB)}.$$

*Chứng minh rằng $P$ là trọng tâm tam giác $ABC$.*

Về phương diện hình học vectơ chúng ta có thể coi trọng tâm $G$ là tâm tỉ cự của bộ ba điểm $(A, B, C)$ với các hệ số $(1, 1, 1)$. Vậy tại sao chúng ta không xét bài toán cho tâm tỉ cự bất kì? Với ý tưởng đó, trong bài báo này chúng tôi xin trình bày một lời giải khác cho tính chất trên đồng thời tổng quát hơn, không những thế lời giải thu được sẽ dẫn chúng ta đến các kết quả tương tự trong không gian.

### 2. Bài toán cơ bản

Trong bài này cách kí hiệu tâm tỉ cự chủ yếu dùng theo bài *Các thuật toán biến đổi tâm tỉ cự trong hình học phẳng*, THTT số 403, tháng 1 năm 2011.

**Bài toán 3.** *Cho tam giác $ABC$ với điểm $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ bất kì không nằm trên các cạnh, không nằm trên đường tròn ngoại tiếp tam giác. Chứng minh rằng*

$$\alpha \cdot \mathcal{P}_{A/(PBC)} = \beta \cdot \mathcal{P}_{B/(PCA)} = \gamma \cdot \mathcal{P}_{C/(PAB)} = (\alpha + \beta + \gamma) \cdot \mathcal{P}_{P/(ABC)}.$$

Ta sẽ đưa ra một bổ đề để giải bài toán trên.

**Bổ đề.** *Cho tam giác $ABC$ với điểm $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ bất kì. Phương tích của $P$ với đường tròn ngoại tiếp tam giác $ABC$ được cho bởi công thức*

$$\mathcal{P}_{P/(ABC)} = -\frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{(\alpha + \beta + \gamma)^2}.$$

**Chứng minh.** Từ hệ thức Leibniz, với mọi điểm $M$ thì

$$\alpha MA^2 + \beta MB^2 + \gamma MC^2 = (\alpha + \beta + \gamma)MP^2 + \alpha PA^2 + \beta PB^2 + \gamma PC^2.$$

Cho $M \equiv O$ là tâm đường tròn ngoại tiếp tam giác $ABC$, ta suy ra

$$(\alpha + \beta + \gamma)R^2 = (\alpha + \beta + \gamma)OP^2 + \alpha PA^2 + \beta PB^2 + \gamma PC^2. \tag{1}$$

Bằng phương pháp bình phương vô hướng ta có thể chỉ ra

$$\alpha PA^2 + \beta PB^2 + \gamma PC^2 = \frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{\alpha + \beta + \gamma}. \tag{2}$$

Kết hợp $(1)$ và $(2)$ ta có

$$\mathcal{P}_{P/(ABC)} = OP^2 - R^2 = -\frac{\alpha PA^2 + \beta PB^2 + \gamma PC^2}{\alpha + \beta + \gamma} = -\frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{(\alpha + \beta + \gamma)^2}. \quad \square$$

**Nhận xét.** Từ công thức tính phương tích ta thấy $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$ thuộc đường tròn ngoại tiếp khi và chỉ khi

$$\mathcal{P}_{P/(ABC)} = 0 \Leftrightarrow -\frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{(\alpha + \beta + \gamma)^2} = 0 \Leftrightarrow \beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2 = 0.$$

Đây chính là phương trình biểu diễn đường tròn ngoại tiếp trong hệ tọa độ tỉ cự. Dùng hệ tọa độ tỉ cự để nghiên cứu hình học tam giác là một hướng đi rất hay và cho nhiều kết quả phong phú. Với ý tưởng hoàn toàn tương tự khi sử dụng hệ thức Leibniz kết hợp định nghĩa phương tích ta có thể tính phương tích của điểm có tọa độ tỉ cự cho trước với một đường tròn bất kì hoặc với một số đường tròn đặc biệt như đường tròn nội tiếp hay đường tròn Euler của tam giác, từ đó suy ra phương trình các đường tròn đặc biệt này. Đây cũng là một chủ đề lớn, xin hẹn các bạn ở một bài viết khác.

**Lời giải bài toán 3.** Ta sẽ xét vị trí tương đối của $P$ với tam giác $ABC$. Vì $A, B, C, P$ là các điểm bất kì trên mặt phẳng nên ta cũng có thể tìm "tọa độ" tỉ cự của $A$ trong tam giác $PBC$ sau đó tính $\mathcal{P}_{A/(PBC)}$ theo công thức trong bổ đề trên. Thật vậy, chúng ta sẽ đưa ra công thức đó thông qua một hệ thức quen thuộc của tâm tỉ cự nếu $\alpha\overrightarrow{PA} + \beta\overrightarrow{PB} + \gamma\overrightarrow{PC} = \vec{0}$ thì với mọi điểm $M$ ta có

$$\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = (\alpha + \beta + \gamma)\overrightarrow{MP}.$$

Cho $M \equiv A$ ta thu được $\beta\overrightarrow{AB} + \gamma\overrightarrow{AC} = (\alpha + \beta + \gamma)\overrightarrow{AP}$ hay $-(\alpha + \beta + \gamma)\overrightarrow{AP} + \beta\overrightarrow{AB} + \gamma\overrightarrow{AC} = \vec{0}$. Từ đây ta thấy $A\left[\dfrac{P}{-(\alpha + \beta + \gamma)}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$.

Áp dụng bổ đề cho điểm $A$ và tam giác $PBC$ ta thu được

$$\mathcal{P}_{A/(PBC)} = -\frac{\beta\gamma a^2 - \beta(\alpha + \beta + \gamma)PB^2 - (\alpha + \beta + \gamma)\gamma PC^2}{(-(\alpha + \beta + \gamma) + \beta + \gamma)^2} = -\frac{\beta\gamma a^2 - (\alpha + \beta + \gamma)(\beta PB^2 + \gamma PC^2)}{\alpha^2}. \quad (*)$$

Ta sẽ tính $\beta PB^2 + \gamma PC^2$. Từ hệ thức Leibniz cho mọi điểm $M$ ta có

$$\alpha MA^2 + \beta MB^2 + \gamma MC^2 = (\alpha + \beta + \gamma)MP^2 + \frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{\alpha + \beta + \gamma}.$$

Nếu cho $M \equiv A$ thì ta thấy

$$\beta c^2 + \gamma b^2 = (\alpha + \beta + \gamma)AP^2 + \frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{\alpha + \beta + \gamma}.$$

Do đó

$$PA^2 = \frac{(\beta + \gamma)(\beta c^2 + \gamma b^2) - \beta\gamma a^2}{(\alpha + \beta + \gamma)^2}.$$

Tương tự cho $M \equiv B$, $M \equiv C$ ta thu được

$$PB^2 = \frac{(\gamma + \alpha)(\gamma b^2 + \alpha c^2) - \gamma\alpha b^2}{(\alpha + \beta + \gamma)^2}, \qquad PC^2 = \frac{(\alpha + \beta)(\alpha b^2 + \beta c^2) - \alpha\beta c^2}{(\alpha + \beta + \gamma)^2}.$$

Tuy nhiên ta không tính trực tiếp mà sẽ tính thông qua công thức

$$\begin{aligned}
\beta PB^2 + \gamma PC^2 &= \alpha PA^2 + \beta PB^2 + \gamma PC^2 - \alpha PA^2 \\
&= \frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{\alpha + \beta + \gamma} - \frac{\alpha(\beta + \gamma)(\beta c^2 + \gamma b^2) - \alpha\beta\gamma a^2}{(\alpha + \beta + \gamma)^2} \\
&= \frac{(\alpha + \beta + \gamma)\beta\gamma a^2 + \alpha(\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2)}{(\alpha + \beta + \gamma)^2}.
\end{aligned}$$

Thế vào đẳng thức $(*)$ ta thu được

$$\mathcal{P}_{A/(PBC)} = -\frac{\beta\gamma a^2 - \dfrac{(\alpha + \beta + \gamma)\beta\gamma a^2 + \alpha(\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2)}{\alpha + \beta + \gamma}}{\alpha^2} = -\frac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{\alpha(\alpha + \beta + \gamma)}.$$

Mặt khác, cũng từ bổ đề ta đã có $\mathcal{P}_{P/(ABC)} = -\dfrac{\beta\gamma a^2 + \gamma\alpha b^2 + \alpha\beta c^2}{(\alpha + \beta + \gamma)^2}$. Từ hai công thức trên suy ra

$$\alpha \cdot \mathcal{P}_{A/(PBC)} = (\alpha + \beta + \gamma)\cdot\mathcal{P}_{P/(ABC)}.$$

Nếu làm tương tự với các đỉnh $B, C$ ta sẽ thu được điều phải chứng minh:

$$\alpha\mathcal{P}_{A/(PBC)} = \beta\mathcal{P}_{B/(PCA)} = \gamma\mathcal{P}_{C/(PAB)} = (\alpha + \beta + \gamma)\mathcal{P}_{P/(ABC)}. \quad \square$$

Tương tự, dựa vào hệ thức Leibniz có thể xây dựng được công thức tính phương tích của một điểm trong hệ tọa độ tỉ cự với mặt cầu ngoại tiếp tứ diện như sau:

**Bổ đề.** *Cho tứ diện $ABCD$ với điểm $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}, \dfrac{D}{\delta}\right]$ bất kì. Kí hiệu $(XYZT)$ là mặt cầu ngoại tiếp tứ diện $XYZT$, ta luôn có phương tích của $P$ đối với mặt cầu ngoại tiếp tứ diện $ABCD$ cho bởi công thức*

$$\mathcal{P}_{P/(ABCD)} = -\frac{\displaystyle\sum_{A,B,C,D} \alpha\beta AB^2}{(\alpha + \beta + \gamma + \delta)^2}.$$

Áp dụng bổ đề trên và làm tương tự cho mặt phẳng ta sẽ thu được:

**Bài toán 4.** *Cho tứ diện $ABCD$ với điểm $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}, \dfrac{D}{\delta}\right]$ bất kì không nằm trên các mặt, không nằm trên mặt cầu ngoại tiếp tứ diện. Khi đó ta có*

$$\alpha\mathcal{P}_{A/(PBCD)} = \beta\mathcal{P}_{B/(PCDA)} = \gamma\mathcal{P}_{C/(PDAB)} = \delta\mathcal{P}_{D/(PABC)} = (\alpha + \beta + \gamma + \delta)\mathcal{P}_{P/(ABCD)}.$$

### 3. Một số ứng dụng cơ bản

Ta thấy bài toán 3 ở trên tổng quát cho các tâm tỉ cự bất kì nên có ứng dụng khá lớn trong mặt phẳng và không gian, chẳng hạn như tính các phương tích $\mathcal{P}_{A/(PBC)}, \mathcal{P}_{B/(PCA)}, \mathcal{P}_{C/(PAB)}$ theo $\mathcal{P}_{P/(ABC)}$. Ở đây ta chỉ nêu ra một số ứng dụng của bài toán 3 với giả thiết trong tam giác có những điểm $P$ thỏa mãn hệ thức $\mathcal{P}_{A/(PBC)} = \mathcal{P}_{B/(PCA)} = \mathcal{P}_{C/(PAB)}$.

Chúng ta quay lại chứng minh **bài toán 2** ở phần mở đầu.

**Chứng minh.** Giả sử $P$ có tọa độ tỉ cự $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$. Áp dụng bài toán 3 ta có

$$\alpha \cdot \mathcal{P}_{A/(PBC)} = \beta \cdot \mathcal{P}_{B/(PCA)} = \gamma \cdot \mathcal{P}_{C/(PAB)}.$$

Như vậy

$$\mathcal{P}_{A/(PBC)} = \mathcal{P}_{B/(PCA)} = \mathcal{P}_{C/(PAB)} \Leftrightarrow (\alpha : \beta : \gamma) = (1 : 1 : 1) \Leftrightarrow P \equiv G\left[\frac{A}{1}, \frac{B}{1}, \frac{C}{1}\right]$$

là trọng tâm tam giác $ABC$. $\square$

Với các chứng minh tương tự, ta đi đến bài toán sau:

**Bài toán 5.** *Cho tam giác $ABC$ và $P$ là điểm bất kì không nằm trên các cạnh, không nằm trên đường tròn ngoại tiếp tam giác thỏa mãn hệ thức*

$$\alpha\mathcal{P}_{A/(PBC)} = \beta\mathcal{P}_{B/(PCA)} = \gamma\mathcal{P}_{C/(PAB)}.$$

*Chứng minh rằng $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}\right]$.*

Bài toán này chính là tổng quát hóa của đề toán **T8/399** với nó có một số hệ quả đơn giản ví dụ như:

**Bài toán 6.** *Cho tam giác $ABC$ ($BC = a$, $AC = b$, $AB = c$) và $P$ là điểm bất kì không nằm trên cạnh, không nằm trên đường tròn ngoại tiếp tam giác thỏa mãn hệ thức*

$$a\mathcal{P}_{A/(PBC)} = b\mathcal{P}_{B/(PCA)} = c\mathcal{P}_{C/(PAB)}.$$

*Chứng minh rằng $P$ là tâm đường tròn nội tiếp tam giác $ABC$.*

Bài toán cho tứ diện được chứng minh hoàn toàn tương tự:

**Bài toán 7.** *Cho tứ diện $ABCD$ với $P$ là điểm bất kì không nằm trên các mặt, không nằm trên mặt cầu ngoại tiếp tứ diện thỏa mãn hệ thức*

$$\alpha\mathcal{P}_{A/(PBCD)} = \beta\mathcal{P}_{B/(PCDA)} = \gamma\mathcal{P}_{C/(PDAB)} = \delta\mathcal{P}_{D/(PABC)}.$$

*Chứng minh rằng $P\left[\dfrac{A}{\alpha}, \dfrac{B}{\beta}, \dfrac{C}{\gamma}, \dfrac{D}{\delta}\right]$.*
