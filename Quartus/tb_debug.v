`timescale 1ns/1ps
module tb_debug;
    reg clk=0;
    always #10 clk=~clk;
    reg [1:0] key=2'b10;
    reg sw0=1, sw1=0;
    reg [11:0] keys=12'h800;
    wire audio, tx;
    wire [11:0] leds;
    wire [9:0] ledr;
    sensopiano_de0_cv dut(.CLOCK_50(clk),.KEY(key),.SW0(sw0),.SW1(sw1),
        .piano_keys(keys),.LEDR(ledr),.piano_leds(leds),
        .esp_txd(tx),.audio_pwm(audio));
    // Acelera apenas os filtros; audio e UART mantem os tempos reais.
    defparam dut.debug_filter.DEBOUNCE_TIME_MS=0;
    time t;
    reg [7:0] data;
    integer i;
    task check_leds(input [11:0] expected);
        begin
            if (leds !== expected || ledr !== expected[9:0])
                $fatal(1,"LEDs externos=%h LEDR=%h mascara esperada=%h",leds,ledr,expected);
        end
    endtask
    // Filtro fisico de 10 ms a 50 MHz, mais sincronizadores e controle.
    task settle_keys;
        repeat (500020) @(negedge clk);
    endtask
    initial begin
        #100; key=3;
        repeat(20) @(negedge clk);
        check_leds(12'h000);
        sw1=1;
        @(negedge tx);
        #(8640/2);
        if(tx!==0) $fatal(1,"Start UART");
        for(i=0;i<8;i=i+1) begin #8640; data[i]=tx; end
        #8640;
        if(tx!==1 || data!==8'h40) $fatal(1,"UART C4: %h",data);
        check_leds(12'h001);
        @(posedge audio); t=$time;
        @(negedge audio);
        if($time-t != 1911120) $fatal(1,"Frequencia C4");
        sw0=0; keys=0; sw1=0;
        repeat(50) @(negedge clk);
        if(audio!==0) $fatal(1,"Saida debug");
        check_leds(12'h000);
        sw1=1;
        @(negedge tx); // reentrada deve retransmitir
        key=2;
        repeat(10) @(negedge clk);
        if(audio!==0 || tx!==1) $fatal(1,"Reset debug");
        check_leds(12'h000);
        sw1=0; key=3;
        for (i=0; i<12; i=i+1) begin
            keys = 12'h001 << i;
            settle_keys;
            check_leds(keys);
        end
        keys=12'h805;
        settle_keys;
        check_leds(12'h805);
        keys=0;
        settle_keys;
        check_leds(12'h000);

        sw0=1;
        repeat(20) @(negedge clk);
        check_leds(12'h000);
        key[1]=0;
        settle_keys;
        check_leds(12'h001); // primeira nota guia, Do
        key[1]=1; keys=12'h001;
        settle_keys;
        check_leds(12'h004); // proxima nota guia, Re
        $display("PASS: LEDs fisicos, 12 teclas, acorde, repouso, reset, guia, debug C4 e UART");
        $finish;
    end
    initial begin #200000000; $fatal(1,"Timeout"); end
endmodule
