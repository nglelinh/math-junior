---
layout: thtt_article
title: "Lời giải cho bài toán chưa có lời giải"
slug: "loi-giai-cho-bai-toan-chua-co-loi-giai"
section: "Bạn có biết?"
author: "Hoàng Đức Tân (Hà Nội)"
issue: 586
month: 4
year: 2026
magazine_pages: "39–42"
pages: "39–42"
lang: vi
permalink: /thtt/586/loi-giai-cho-bai-toan-chua-co-loi-giai/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/photos/sec-ban-co-biet.webp' | relative_url }}" alt="Chuyên mục Bạn có biết?">
</figure>

Władysław Hugo Dionizy Steinhaus (1887–1972) là nhà toán học Ba Lan nổi tiếng trong thế kỷ 20, ông có rất nhiều công trình toán học, nhưng đặc biệt với các bạn học sinh phổ thông ông đã để lại bộ sách toán dành cho lứa tuổi học sinh phổ thông gồm 3 cuốn: *Kính vạn hoa toán học*, *Trăm bài toán*, *Thêm Trăm bài toán nữa* với các lời giải hay, đẹp và gắn liền với cuộc sống thực tế. Các cuốn sách nổi tiếng này đã được dịch ra ở nhiều nước trên thế giới và được rất nhiều người yêu thích.

Trong cuốn *Trăm bài toán*, ở phần cuối ông nêu ra các bài toán mà theo ông **vẫn chưa có lời giải**. Trong đó có bài toán sau đây.

### Ba nửa đường thẳng trong không gian

*Ba nửa đường thẳng trong không gian có cùng một gốc và tạo thành các góc phẳng $a, b$ và $c$ (các mặt của một góc tam diện). Bất đẳng thức nào từ $(1)$ đến $(5)$ dưới đây là đúng và bất đẳng thức nào là sai nói chung?*

1. $a + b > c$.
2. $\sin a + \sin b > \sin c$.
3. $\sin\dfrac{a}{2} + \sin\dfrac{b}{2} > \sin\dfrac{c}{2}$.
4. $\sin^2 a + \sin^2 b > \sin^2 c$.
5. $\sin^2\dfrac{a}{2} + \sin^2\dfrac{b}{2} > \sin^2\dfrac{c}{2}$.

Trong bài báo này sẽ trình bày lời giải của bài toán này.

## I. Chứng minh bất đẳng thức (1) đúng cho mọi góc tam diện

Để chứng minh $(1)$, ta cần sử dụng định lý Hinge (hay còn được gọi là định lý bản lề) sau.

**Định lý Hinge thuận.** *Nếu hai tam giác có hai cặp cạnh tương ứng bằng nhau, nhưng góc xen giữa ở tam giác thứ nhất lớn hơn góc xen giữa ở tam giác thứ hai thì cạnh đối diện với góc đó ở tam giác thứ nhất sẽ lớn hơn cạnh đối diện ở tam giác thứ hai.*

Cụ thể: Nếu $\triangle ABC$ và $\triangle A'B'C'$ có $AB = A'B'$, $AC = A'C'$ và $\widehat{BAC} > \widehat{B'A'C'}$ thì $BC > B'C'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art09-fig01.svg' | relative_url }}" alt="Hình vẽ chứng minh định lý Hinge thuận">
</figure>

*Chứng minh.* Trên cùng một nửa mặt phẳng bờ $AC$ có chứa điểm $B$ ta dựng tia $Ax$ sao cho $\widehat{CAx} = \widehat{B'A'C'}$. Trên tia $Ax$ ta lấy điểm $D$ sao cho $AD = A'B'$. Vì $AB = A'B'$ nên $AD = AB$. Vì $\widehat{BAC} > \widehat{B'A'C'}$ nên tia $AD$ sẽ nằm giữa hai tia $AB$ và $AC$.

Hai tam giác $ADC$ và $A'B'C'$ có $AD = A'B'$ (cách dựng), $\widehat{DAC} = \widehat{B'A'C'}$ (cách dựng) và $AC = A'C'$ (giả thiết) nên $\triangle ADC = \triangle A'B'C'$ (c.g.c). Từ đó suy ra $DC = B'C' \quad (1a)$.

Vẽ tia phân giác $Am$ của góc $\widehat{DAB}$ ($Am$ nằm giữa $AB$ và $AD$). Gọi $E$ là giao điểm của $Am$ với $BC$. Hai tam giác $ABE$ và $ADE$ có $AB = AD$ (cách dựng), $\widehat{BAE} = \widehat{DAE}$ (do $Am$ là phân giác của $\widehat{DAB}$) và $AE$ là cạnh chung, cho nên $\triangle ABE = \triangle ADE$ (c.g.c). Suy ra $BE = DE \quad (1b)$.

Trong $\triangle EDC$, theo bất đẳng thức tam giác có $DE + EC > DC \quad (1c)$.

Từ $(1a), (1b), (1c)$ ta có $BE + EC > B'C'$. Nhưng $BE + EC = BC$. Do đó $BC > B'C'$ (đpcm). Định lý Hinge thuận đã được chứng minh.

**Định lý Hinge đảo.** *Nếu hai tam giác có hai cặp cạnh tương ứng bằng nhau, nhưng cạnh thứ ba của tam giác thứ nhất lớn hơn cạnh thứ ba của tam giác thứ hai, thì góc đối diện với cạnh đó ở tam giác thứ nhất sẽ lớn hơn góc đối diện ở tam giác thứ hai.*

Cụ thể: Nếu $\triangle ABC$ và $\triangle A'B'C'$ có $AB = A'B'$, $AC = A'C'$ và $BC > B'C'$ thì $\widehat{BAC} > \widehat{B'A'C'}$.

*Chứng minh.* Giả sử ngược lại rằng $\widehat{BAC} \le \widehat{B'A'C'}$. Ta xét hai trường hợp:
- TH1: $\widehat{BAC} = \widehat{B'A'C'}$. Khi đó $\triangle ABC = \triangle A'B'C'$ (c.g.c), suy ra $BC = B'C'$ (mâu thuẫn với giả thiết $BC > B'C'$).
- TH2: $\widehat{BAC} < \widehat{B'A'C'}$. Khi đó theo định lý Hinge thuận ta sẽ có $BC < B'C'$ (mâu thuẫn với giả thiết $BC > B'C'$).

Do đó $\widehat{BAC} > \widehat{B'A'C'}$ (đpcm). Định lý Hinge đảo đã được chứng minh.

- **Bây giờ ta sẽ chứng minh $(1)$: $a + b > c$.**

Nếu $c$ không phải là góc lớn nhất trong ba góc $a, b, c$ thì đương nhiên là $a + b > c$. Vậy ta sẽ phải chứng minh $(1)$ đúng trong trường hợp $c$ là góc lớn nhất trong ba góc $a, b, c$.

Gọi $SABC$ là góc tam diện đỉnh $S$ với $\widehat{ASB} = c$, $\widehat{BSC} = a$, $\widehat{CSA} = b$ (hình vẽ). Trong mặt phẳng $(ASB)$ ta vẽ tia $SD$ sao cho $\widehat{ASD} = \widehat{ASC} = b$. Vì $c > b$ nên tia $SD$ sẽ nằm giữa hai tia $SA$ và $SB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art09-fig02.svg' | relative_url }}" alt="Hình vẽ chứng minh bất đẳng thức góc tam diện a + b > c">
</figure>

Lấy điểm $B$ trên $SB$ và điểm $A$ trên $SA$ tùy ý. Lấy điểm $C$ trên $SC$ sao cho $SC = SD$ (với $D$ là giao điểm của $AB$ và $SD$).

Hai tam giác $ASC$ và $ASD$ có $SA$ chung, $SC = SD$ (cách dựng) và $\widehat{ASC} = \widehat{ASD} = b$ (cách dựng), cho nên $\triangle ASC = \triangle ASD$ (c.g.c). Từ đó suy ra $AC = AD$.

Trong tam giác $ABC$ ta có $AC + CB > AB$ (BĐT tam giác). Nhưng $AB = AD + DB$ và $AC = AD$ nên $AD + CB > AD + DB$ suy ra $CB > DB \quad (1d)$.

Xét hai tam giác $BSC$ và $BSD$ có $SB$ chung, $SC = SD$ (cách dựng) và cạnh đối diện $CB > DB$ (do $(1d)$) nên theo định lý Hinge nghịch ta có $\widehat{BSC} > \widehat{BSD}$ hay $a > \widehat{BSD} \quad (1e)$.

Ta có $c = \widehat{ASB} = \widehat{ASD} + \widehat{DSB} = b + \widehat{DSB}$. Kết hợp với $(1e)$ ta nhận được $a + b > b + \widehat{DSB} = c$. Vậy $a + b > c$ (đpcm).

## II. Chứng minh bất đẳng thức (2): $\sin a + \sin b > \sin c$ đúng với mọi góc phẳng của tam diện

Để chứng minh $(2)$, ta cần tới hai bổ đề sau.

**Bổ đề 1.** *Mọi góc phẳng của một góc tam diện không suy biến luôn nhỏ hơn $\pi$.*

*Chứng minh.* Giả sử $Sxyz$ là góc tam diện đỉnh $S$ không suy biến (tức là $Sxyz$ không đồng phẳng). Khi đó nếu ta cắt tam diện $Sxyz$ bằng một mặt phẳng $(\alpha)$ nào đó không đi qua đỉnh $S$ thì mặt phẳng $(\alpha)$ sẽ cắt các tia $Sx, Sy, Sz$ của tam diện tương ứng tại ba điểm phân biệt $A, B, C$. Khi đó mỗi góc phẳng $a, b, c$ của tam diện $Sxyz$ sẽ là một trong các góc phẳng của một trong ba tam giác $SBC, SCA, SAB$. Nhưng tổng các góc phẳng của một tam giác (không suy biến) luôn bằng $\pi$. Do đó $0 < a, b, c < \pi$ (đpcm).

**Bổ đề 2.** *Nếu $a, b, c$ là các góc phẳng của một tam diện không suy biến thì $a + b + c < 2\pi$.*

*Chứng minh.* Giả sử $Sxyz$ là góc tam diện đỉnh $S$ không suy biến. Cắt tam diện bởi một mặt phẳng nào đó tạo thành tam giác $ABC$ với $\widehat{ASB} = c, \widehat{BSC} = a, \widehat{CSA} = b$. Trong các tam giác $SAB, SBC, SCA$ ta có:

$$\widehat{SAB} + \widehat{SBA} = \pi - c; \quad \widehat{SBC} + \widehat{SCB} = \pi - a; \quad \widehat{SCA} + \widehat{SAC} = \pi - b.$$

Cộng vế với vế các đẳng thức trên thu được:

$$(\widehat{SAB} + \widehat{SBA}) + (\widehat{SBC} + \widehat{SCB}) + (\widehat{SCA} + \widehat{SAC}) = 3\pi - (a + b + c) \quad (*).$$

Tại mỗi đỉnh $A, B, C$ của tam giác đáy ta có một góc tam diện. Áp dụng bất đẳng thức $(1)$ cho các tam diện đỉnh $A, B, C$ ta có:

$$\widehat{SAB} + \widehat{SAC} > \widehat{BAC}; \quad \widehat{SBA} + \widehat{SBC} > \widehat{ABC}; \quad \widehat{SCB} + \widehat{SCA} > \widehat{BCA}.$$

Cộng vế với vế ba bất đẳng thức này và sử dụng $(*)$ ta nhận được:

$$3\pi - (a + b + c) > \widehat{BAC} + \widehat{ABC} + \widehat{BCA} = \pi.$$

Do đó $a + b + c < 2\pi$ (đpcm).

- **Bây giờ ta sẽ chứng minh bất đẳng thức $(2)$.**

Ta có $\sin a + \sin b = 2\sin\dfrac{a + b}{2}\cos\dfrac{a - b}{2}$ và $\sin c = 2\sin\dfrac{c}{2}\cos\dfrac{c}{2}$.

Do bất đẳng thức $(1)$: $a + b > c$ nên $\dfrac{a + b}{2} > \dfrac{c}{2}$, và từ bổ đề 2 ta có $\dfrac{a + b}{2} < \pi - \dfrac{c}{2}$. Do đó $\sin\dfrac{a + b}{2} > \sin\dfrac{c}{2} \quad (2a)$.

Do bất đẳng thức $(1)$ nên $\lvert a - b \rvert < c$ hay $\dfrac{\lvert a - b \rvert}{2} < \dfrac{c}{2}$. Vì hàm $\cos$ nghịch biến trên $\left(0; \dfrac{\pi}{2}\right)$ nên $\cos\dfrac{a - b}{2} > \cos\dfrac{c}{2} \quad (2b)$.

Từ $(2a)$ và $(2b)$ suy ra:

$$2\sin\frac{a + b}{2}\cos\frac{a - b}{2} > 2\sin\frac{c}{2}\cos\frac{c}{2}.$$

Do đó $\sin a + \sin b > \sin c$ (đpcm).

## III. Chứng minh bất đẳng thức (3): $\sin\dfrac{a}{2} + \sin\dfrac{b}{2} > \sin\dfrac{c}{2}$ đúng cho mọi góc tam diện

Gọi $Sxyz$ là tam diện đỉnh $S$ với $\widehat{xSy} = c$, $\widehat{ySz} = a$, $\widehat{zSx} = b$. Lấy điểm $A$ trên $Sx$, điểm $B$ trên $Sy$ và điểm $C$ trên $Sz$ sao cho $SA = SB = SC = 1$. Ta tính được độ dài các cạnh của tam giác $ABC$ là:

$$BC = 2\sin\frac{a}{2}; \quad AC = 2\sin\frac{b}{2}; \quad AB = 2\sin\frac{c}{2}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/586/figures/art09-fig03.svg' | relative_url }}" alt="Hình vẽ tam diện Sxyz với SA = SB = SC = 1">
</figure>

Vì ba điểm tạo thành một tam giác không suy biến trong không gian 3 chiều nên theo bất đẳng thức tam giác ta luôn có $BC + CA > AB$, hay:

$$2\sin\frac{a}{2} + 2\sin\frac{b}{2} > 2\sin\frac{c}{2}.$$

Do đó $\sin\dfrac{a}{2} + \sin\dfrac{b}{2} > \sin\dfrac{c}{2}$ (đpcm).

- Sau nhiều nỗ lực chứng minh các bất đẳng thức $(4)$ và $(5)$ không thành công, câu hỏi đặt ra là phải tìm phản ví dụ cho các khẳng định $(4)$ và $(5)$. Để tìm các phản ví dụ đó, trước tiên ta lưu ý tới định lý sau.

**Định lý (Tồn tại góc tam diện).** *Một tam diện không suy biến tồn tại khi và chỉ khi các góc phẳng $a, b, c$ của nó thỏa mãn các điều kiện sau:*

a) $a + b > c$; b) $b + c > a$; c) $c + a > b$; d) $0 < a + b + c < 2\pi$.

*Chứng minh điều kiện cần:* Việc chứng minh các khẳng định a), b), c) hoàn toàn giống như chứng minh bất đẳng thức $(1)$, còn khẳng định d) chính là bổ đề 1 và bổ đề 2 ở trên.

*Chứng minh điều kiện đủ:* Giả sử có ba góc $a, b, c$ thỏa mãn các điều kiện a), b), c), d). Ký hiệu mặt cầu tâm $S$ bán kính $R = 1$ là $(S; 1)$. Ta dựng ba điểm $A, B, C \in (S; 1)$ gồm 4 bước:
1. Cố định cạnh $SA, SB$. Lấy hai điểm $A, B \in (S; 1)$ sao cho độ dài cung $AB = c$.
2. Gọi $C_A$ là đường tròn nằm trên $(S; 1)$ có tâm $A$ và bán kính cung bằng $b$; gọi $C_B$ là đường tròn nằm trên $(S; 1)$ có tâm $B$ và bán kính cung bằng $a$.
3. Từ điều kiện $a + b > c$ và $\lvert a - b \rvert < c$, hai đường tròn $C_A$ và $C_B$ cắt nhau tại hai điểm đối xứng nhau qua mặt phẳng chứa cung $AB$. Gọi một giao điểm là $C$.
4. Vì $a + b + c < 2\pi$ nên điểm $C$ không nằm trên cung lớn $AB$. Do đó 3 tia $SA, SB, SC$ không đồng phẳng hay góc tam diện $SABC$ không suy biến.

Nhận xét rằng hàm số $y = \sin x$ đồng biến trên khoảng $\left(0; \dfrac{\pi}{2}\right)$. Kết hợp với định lý tồn tại góc tam diện, chiến lược tìm phản ví dụ là: *"Chọn $a, b$ nhỏ, trong khi $c$ gần bằng tổng $a + b$ để tối đa hóa giá trị của $\sin c$ và $\sin^2\dfrac{c}{2}$."*

## IV. Bất đẳng thức (4): $\sin^2 a + \sin^2 b > \sin^2 c$ không đúng trong trường hợp tổng quát

Ta lựa chọn $a = 20^\circ, b = 20^\circ, c = 38^\circ$. Dễ dàng kiểm tra các góc $a, b, c$ thỏa mãn các điều kiện của định lý nên chúng tạo thành một góc tam diện không suy biến. Tính toán cụ thể:

$$\sin^2 20^\circ \approx (0{,}342)^2 \approx 0{,}117; \quad \sin^2 20^\circ + \sin^2 20^\circ \approx 0{,}234;$$

$$\sin^2 38^\circ \approx (0{,}616)^2 \approx 0{,}379.$$

Rõ ràng $\sin^2 20^\circ + \sin^2 20^\circ \approx 0{,}234 < \sin^2 38^\circ \approx 0{,}379$. Vậy BĐT $(4)$ không đúng trong trường hợp tổng quát (đpcm).

## V. Bất đẳng thức (5): $\sin^2\dfrac{a}{2} + \sin^2\dfrac{b}{2} > \sin^2\dfrac{c}{2}$ không đúng trong trường hợp tổng quát

Cụ thể ta chọn $a = 40^\circ, b = 40^\circ, c = 70^\circ$. Các góc $a, b, c$ thỏa mãn định lý tồn tại góc tam diện. Tính toán cụ thể:

$$\sin^2\frac{40^\circ}{2} = \sin^2 20^\circ \approx 0{,}342^2 \approx 0{,}117; \qquad \sin^2\frac{70^\circ}{2} = \sin^2 35^\circ \approx 0{,}5736^2 \approx 0{,}329.$$

Do đó $\sin^2\dfrac{40^\circ}{2} + \sin^2\dfrac{40^\circ}{2} \approx 0{,}234 < \sin^2 35^\circ \approx 0{,}329$. Vì thế BĐT $(5)$ không đúng với mọi góc tam diện không suy biến (đpcm).

*Các bạn thân mến!* Như vậy bài toán chưa có lời giải của H. Steinhaus đã được giải quyết trọn vẹn. Trong quá trình giải bài toán ta thu được định lý thú vị về sự tồn tại của góc tam diện rất hữu ích trong hình học không gian 3 chiều. Hy vọng rằng có thể có những lời giải ngắn gọn hoặc dễ hiểu hơn. Các bạn hãy thử sức xem.
