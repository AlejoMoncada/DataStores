#!/bin/bash
# Script para convertir los informes Markdown a PDF
# Alejandro Moncada - Actividad 4 - Maestría IA - Universidad de la Sabana

echo "=========================================="
echo "CONVERTIDOR DE INFORMES A PDF"
echo "=========================================="
echo ""

# Verificar si pandoc está instalado
if command -v pandoc &> /dev/null; then
    echo "✅ Pandoc encontrado. Convirtiendo a PDF..."

    # Convertir informe completo
    pandoc INFORME_EJECUTIVO_COMPLETO.md \
        -o "Moncada_Alejandro_Actividad4_InformeCompleto.pdf" \
        --pdf-engine=xelatex \
        -V geometry:margin=1in \
        -V fontsize=11pt \
        --toc \
        --toc-depth=2

    if [ $? -eq 0 ]; then
        echo "✅ Informe completo convertido: Moncada_Alejandro_Actividad4_InformeCompleto.pdf"
    else
        echo "❌ Error al convertir informe completo"
    fi

    # Convertir resumen ejecutivo
    pandoc RESUMEN_EJECUTIVO_1_PAGINA.md \
        -o "Moncada_Alejandro_Actividad4_ResumenEjecutivo.pdf" \
        --pdf-engine=xelatex \
        -V geometry:margin=1in \
        -V fontsize=11pt

    if [ $? -eq 0 ]; then
        echo "✅ Resumen ejecutivo convertido: Moncada_Alejandro_Actividad4_ResumenEjecutivo.pdf"
    else
        echo "❌ Error al convertir resumen ejecutivo"
    fi

    echo ""
    echo "🎉 Conversión completada!"

else
    echo "⚠️  Pandoc no está instalado."
    echo ""
    echo "Opciones para convertir a PDF:"
    echo ""
    echo "OPCIÓN 1: Instalar Pandoc (recomendado)"
    echo "  macOS: brew install pandoc"
    echo "  Luego ejecuta este script nuevamente"
    echo ""
    echo "OPCIÓN 2: Usar herramientas online"
    echo "  - https://www.markdowntopdf.com/"
    echo "  - https://md2pdf.netlify.app/"
    echo "  Arrastra INFORME_EJECUTIVO_COMPLETO.md"
    echo ""
    echo "OPCIÓN 3: Usar VSCode"
    echo "  1. Instala extensión 'Markdown PDF'"
    echo "  2. Abre INFORME_EJECUTIVO_COMPLETO.md"
    echo "  3. Click derecho → 'Markdown PDF: Export (pdf)'"
    echo ""
    echo "OPCIÓN 4: Navegador web"
    echo "  1. Abre INFORME_EJECUTIVO_COMPLETO.md en navegador"
    echo "  2. Ctrl/Cmd + P → Imprimir"
    echo "  3. Selecciona 'Guardar como PDF'"
    echo ""
fi

echo ""
echo "Archivos listos para entrega:"
echo "  📄 Moncada_Alejandro_Actividad4_InformeCompleto.pdf"
echo "  📄 Moncada_Alejandro_Actividad4_ResumenEjecutivo.pdf"
echo "  📂 visualizaciones/ (6 imágenes PNG)"
echo ""
